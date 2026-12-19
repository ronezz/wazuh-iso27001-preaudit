#!/usr/bin/env python3
import argparse
import json
import os
from datetime import datetime, timezone

import requests
import urllib3

PAGE_SIZE = 500


class WazuhAPI:
    def __init__(self, url, user, password, verify):
        self.url = url.rstrip("/")
        self.session = requests.Session()
        self.session.verify = verify
        r = self.session.post(f"{self.url}/security/user/authenticate", auth=(user, password), timeout=30)
        if r.status_code != 200:
            raise SystemExit(f"Login failed ({r.status_code}): {r.text}")
        self.session.headers["Authorization"] = "Bearer " + r.json()["data"]["token"]

    def get_all(self, path, params=None):
        params = dict(params or {})
        items, offset = [], 0
        while True:
            params.update(limit=PAGE_SIZE, offset=offset)
            r = self.session.get(self.url + path, params=params, timeout=60)
            r.raise_for_status()
            data = r.json()["data"]
            items += data.get("affected_items", [])
            offset += PAGE_SIZE
            if offset >= data.get("total_affected_items", 0):
                return items


def parse_compliance(check):
    result = {}
    for item in check.get("compliance", []):
        for value in str(item.get("value", "")).split(","):
            if value.strip():
                result.setdefault(item.get("key"), []).append(value.strip())
    return result


def main():
    parser = argparse.ArgumentParser(description="Export failed Wazuh SCA checks to JSON")
    parser.add_argument("-o", "--output", default="data/sca_failed.json")
    parser.add_argument("--agents", help="comma separated agent IDs (default: all)")
    parser.add_argument("--include-manager", action="store_true")
    args = parser.parse_args()

    password = os.environ.get("WAZUH_PASSWORD")
    if not password:
        raise SystemExit("WAZUH_PASSWORD is not set")
    ca = os.environ.get("WAZUH_CA")
    if not ca:
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    api = WazuhAPI(os.environ.get("WAZUH_URL", "https://localhost:55000"),
                   os.environ.get("WAZUH_USER", "wazuh-wui"), password, ca or False)

    agents = api.get_all("/agents", {"status": "active,disconnected",
                                     "select": "id,name,ip,status,os.name,os.version"})
    if args.agents:
        wanted = {a.strip() for a in args.agents.split(",")}
        agents = [a for a in agents if a["id"] in wanted]
    if not args.include_manager:
        agents = [a for a in agents if a["id"] != "000"]

    output = {"generated_at": datetime.now(timezone.utc).isoformat(), "wazuh_url": api.url, "agents": []}
    for agent in agents:
        policies = []
        for policy in api.get_all(f"/sca/{agent['id']}"):
            failed = api.get_all(f"/sca/{agent['id']}/checks/{policy['policy_id']}", {"result": "failed"})
            policies.append({
                "policy_id": policy.get("policy_id"), "name": policy.get("name"),
                "score": policy.get("score"), "pass": policy.get("pass"), "fail": policy.get("fail"),
                "total_checks": policy.get("total_checks"), "end_scan": policy.get("end_scan"),
                "failed_checks": [{
                    "check_id": c.get("id"), "title": c.get("title"), "description": c.get("description"),
                    "rationale": c.get("rationale"), "remediation": c.get("remediation"),
                    "compliance": parse_compliance(c), "references": c.get("references"),
                    "rules": c.get("rules"), "result": c.get("result")} for c in failed]})
            print(f"[{agent['id']}] {agent.get('name')} {policy.get('policy_id')}: "
                  f"{len(failed)} failed (score {policy.get('score')}%)")
        output["agents"].append({"id": agent["id"], "name": agent.get("name"), "ip": agent.get("ip"),
                                 "status": agent.get("status"), "os": agent.get("os", {}),
                                 "policies": policies})

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"Saved to {args.output}")


if __name__ == "__main__":
    main()
