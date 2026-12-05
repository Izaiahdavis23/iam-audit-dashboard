"""Integration test with a FAKE AWS account (moto). Nothing touches real AWS."""
import boto3
from moto import mock_aws

from app.collector import collect_users
from app.rules import audit

POLICY = '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":"*","Resource":"*"}]}'


@mock_aws
def test_collects_users_from_fake_aws():
    iam = boto3.client("iam", region_name="us-east-1")
    iam.create_user(UserName="risky")
    # moto's fake account doesn't ship AWS's managed policies, so make one with the same name
    admin = iam.create_policy(
        PolicyName="AdministratorAccess",
        PolicyDocument=POLICY,
    )
    iam.attach_user_policy(UserName="risky", PolicyArn=admin["Policy"]["Arn"])
    iam.put_user_policy(UserName="risky", PolicyName="temp", PolicyDocument=POLICY)
    iam.create_access_key(UserName="risky")

    users = collect_users(iam)

    assert users[0]["name"] == "risky"
    assert users[0]["attached_policies"] == ["AdministratorAccess"]
    assert users[0]["inline_policies"] == ["temp"]
    assert users[0]["mfa_enabled"] is False
    assert len(users[0]["access_keys"]) == 1

    rules = {f.rule for f in audit(users)}
    assert rules == {"direct_admin_policy", "inline_policy", "mfa_missing"}  # new key isn't old yet
