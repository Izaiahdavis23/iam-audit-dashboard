"""Collector: the "shopping trip" to AWS.

Uses Boto3 to read every IAM user and turn each one into the plain dict
that rules.py expects. This is the only file that talks to AWS.
"""
from __future__ import annotations  # lets Python 3.9 read the newer type-hint style
import boto3


def collect_users(iam=None) -> list[dict]:
    iam = iam or boto3.client("iam")
    users = []
    # Paginators handle accounts with more users than fit in one API response
    for page in iam.get_paginator("list_users").paginate():
        for u in page["Users"]:
            name = u["UserName"]
            attached = iam.list_attached_user_policies(UserName=name)["AttachedPolicies"]
            inline = iam.list_user_policies(UserName=name)["PolicyNames"]
            mfa = iam.list_mfa_devices(UserName=name)["MFADevices"]
            keys = iam.list_access_keys(UserName=name)["AccessKeyMetadata"]
            users.append({
                "name": name,
                "attached_policies": [p["PolicyName"] for p in attached],
                "inline_policies": inline,
                "mfa_enabled": len(mfa) > 0,
                "access_keys": [
                    {"id": k["AccessKeyId"], "created": k["CreateDate"], "status": k["Status"]}
                    for k in keys
                ],
            })
    return users
