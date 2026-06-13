#!/usr/bin/env python3
"""pilot-hello: 배포 검증용 최소 스크립트. 절대경로 비종속 — 인자로만 동작."""
import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="ai_agent_skills pilot skill")
    p.add_argument("--name", default="world", help="greeting target")
    args = p.parse_args()
    print(f"hello, {args.name} - pilot-hello skill is reachable.")


if __name__ == "__main__":
    main()
