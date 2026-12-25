In this article






# Billing and usage





Understand which GitHub Actions usage is included with your plan, when charges apply, and which usage limits administrators can manage.



Copy markdown
Copy markdownUse with any LLMView as Markdown (opens in new tab)Open page in another tabAsk Copilot (opens in new tab)Open directly in Copilot Chat






## In this article






## About billing for GitHub Actions


GitHub Actions usage is free for standard GitHub-hosted runners in public repositories, and for self-hosted runners. See Choosing the runner for a job.


For private repositories, each GitHub account receives storage and a monthly included compute usage, depending on the account's plan. The cost of eligible runner usage draws from the included compute usage, which is also available for cloud sandbox compute and memory. Additional usage is billed to your account. For more information, see GitHub Actions billing.


## Availability


GitHub Actions is available on all GitHub products, but GitHub Actions is not available for private repositories owned by accounts using legacy per-repository plans. See GitHub's plans.


## Usage limits and policy


There are several limits on GitHub Actions usage when using GitHub-hosted runners. See Actions limits.


In addition to the usage limits, you must ensure that you use GitHub Actions within the GitHub Terms of Service. For more information on GitHub Actions-specific terms, see the GitHub Additional Product Terms.


## GitHub Actions usage metrics


Organization owners and users with the "View organization Actions metrics" permission can view GitHub Actions usage metrics for their organization. These metrics can help you understand how and where your Actions minutes are being used. For more information, see Viewing GitHub Actions metrics for your organization.


When you view usage metrics, it is important to remember that GitHub Actions usage metrics do not apply minute multipliers to the metrics displayed. While they can help you understand your bill, their primary purpose is to help you understand how and where Actions minutes are being used in your organization.


For more information about minute multipliers, see GitHub Actions billing.


## Billing for reusable workflows


If you reuse a workflow, billing is always associated with the caller workflow. Assignment of GitHub-hosted runners is always evaluated using only the caller's context. The caller cannot use GitHub-hosted runners from the called repository.


For more information see, Reuse workflows.


## Next steps


You can manage your GitHub Actions usage and retention policies for your repository, organization, or enterprise account. For more information, see:



Managing GitHub Actions settings for a repository


Configuring the retention period for checks, workflow runs, commit statuses, artifacts, and logs in your organization


Disabling or limiting GitHub Actions for your organization


Enforcing policies for GitHub Actions in your enterprise