# Session 6 — Final lab solutions

Runnable SMS API combining the independent challenge solutions from
`sqlabs/Session6 - for instructor/labs/final-lab/solutions/`:

- `main.py` uses option A's policy to reject unexpected request fields.
- `test_extra_fields.py` and `test_response_format.py` contain options A and B's checks.
- The model, dependencies, Docker files and five baseline tests come from the completed Lab 1 solution.
- The repository workflow adapts option C to run on pushes affecting this folder.

## Set up and test

Use Python 3.10. From the repository root on macOS/Linux:

```bash
cd session6-final-lab
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Expected: **7 passed**. Keep `model.joblib` beside `main.py`.

## Run the API

From this folder with the environment activated:

```bash
python -m uvicorn main:app --reload
```

Open <http://127.0.0.1:8000/docs>. TestClient runs the tests directly, so a running Uvicorn server is optional for testing.

## Run the ECR image with the chat UI

Install the AWS CLI and Docker with Compose v2, start Docker, and configure your
local AWS credentials (for example, `aws configure` or `aws sso login` for your
profile). Your AWS identity needs ECR pull access to `perfect_ml_model` in
`eu-west-3`, including `ecr:GetAuthorizationToken`, `ecr:BatchGetImage`, and
`ecr:GetDownloadUrlForLayer`. The requested image tag must already be published.

From the repository root:

```bash
./session6-final-lab/run-local.sh
```

The script logs Docker in to ECR, pulls `perfect_ml_model:latest`, builds the
existing chat UI from `sqlabs/lab4/docker/chat-client`, and starts both services
with [Compose](compose.yaml). It waits for their health checks before printing
the UI address: **http://localhost:8080**. The UI forwards requests to the API
over the Compose network.

To run a specific CI commit tag, use another port, or select an AWS profile:

```bash
./session6-final-lab/run-local.sh <commit-sha>
FRONTEND_PORT=8081 ./session6-final-lab/run-local.sh
AWS_PROFILE=my-profile ./session6-final-lab/run-local.sh
```

View logs or stop the stack from the repository root:

```bash
docker compose -f session6-final-lab/compose.yaml logs --tail=50
docker compose -f session6-final-lab/compose.yaml down
```

Authentication follows the [AWS ECR login instructions](https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry_auth.html).

## Send an invalid request schema

To demonstrate an unexpected field in the chat UI:

1. Open http://localhost:8080 and enter a short message such as `Meeting at five`.
2. Check **Include "unexpected": true**. The request JSON preview shows
   `{"message":"Meeting at five","unexpected":true}`.
3. Click **Classify**. The API returns HTTP 422 with
   `unexpected: Extra inputs are not permitted` because `extra="forbid"` rejects
   additional fields. This is the behavior protected by `test_extra_fields.py`.
4. Uncheck the option and submit the same message to get a normal prediction.

To demonstrate a wrong field type instead, use the numeric-input script below.

With the Compose stack running, run this from a terminal at the repository root:

```bash
./session6-final-lab/demo-invalid-schema.sh
```

The script sends `{"message":123}` to `http://127.0.0.1:8080/api/predict`.
The `message` field requires a string, so the API rejects this numeric value
before running the model. Expected response: **HTTP 422** with this body:

```json
{
  "detail": [
    {
      "type": "string_type",
      "loc": ["body", "message"],
      "msg": "Input should be a valid string",
      "input": 123
    }
  ]
}
```

A valid request, such as `{"message":"Meeting at five"}`, returns HTTP 200
with a `label`. The numeric-input case is already covered by `test_invalid_input`
in `test_api.py`.

For a different UI port, use `FRONTEND_PORT=8081` or pass the frontend URL:

```bash
./session6-final-lab/demo-invalid-schema.sh http://127.0.0.1:8081
```

## CI

Commit both `session6-final-lab/` and
`.github/workflows/session6-final-lab-ci.yml` from the repository root so GitHub
receives the project and its workflow together.

[Session 6 Final Lab CI](../.github/workflows/session6-final-lab-ci.yml) runs on
branch pushes that change `session6-final-lab/**` or the workflow itself. You can
also run it manually from the Actions tab. It installs the dependencies, runs
`python -m pytest -q`, then builds `sms-api:ci` using this folder as the Docker
build context. A failing test prevents the build and publish steps from running.

After the tests and build pass on `main`, the workflow authenticates to AWS using
GitHub OIDC and pushes the same image to:

```text
295257193777.dkr.ecr.eu-west-3.amazonaws.com/perfect_ml_model:<commit-sha>
295257193777.dkr.ecr.eu-west-3.amazonaws.com/perfect_ml_model:latest
```

Other branches run the tests and build. Publishing uses the existing repository
secret `AWS_DEPLOY_ROLE_ARN`, which must identify an IAM role in account
`295257193777` that trusts GitHub Actions for
`repo:Dimon7128/marcotech:ref:refs/heads/main`. The ECR repository
`perfect_ml_model` must exist in `eu-west-3` and allow the `latest` tag to be
updated.

The food-tier Terraform role currently limits ECR access to its two app
repositories. If `AWS_DEPLOY_ROLE_ARN` points to that role, add the following
permission policy to it before running this workflow on `main`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "ecr:GetAuthorizationToken",
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "ecr:BatchCheckLayerAvailability",
        "ecr:InitiateLayerUpload",
        "ecr:UploadLayerPart",
        "ecr:CompleteLayerUpload",
        "ecr:PutImage",
        "ecr:BatchGetImage"
      ],
      "Resource": "arn:aws:ecr:eu-west-3:295257193777:repository/perfect_ml_model"
    }
  ]
}
```

See AWS's [ECR push permissions](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-push-iam.html)
and [GitHub OIDC setup](https://github.com/aws-actions/configure-aws-credentials#oidc-configuration-details).

To build the same image locally, run from this folder:

```bash
docker build -f dockerfile -t sms-api:ci .
```
