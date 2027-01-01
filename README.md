<h1><img src="./assets/platform.svg" width="100%" alt="Gabriel Lima Monroi — Platform Engineer in São Paulo, Brazil"></h1>

[LinkedIn](https://www.linkedin.com/in/gabriel-lima-monroi-7344a393/) &nbsp; · &nbsp; [Red Hat Summit São Paulo](https://www.linkedin.com/feed/update/urn:li:activity:7526833663309787136/) &nbsp; · &nbsp; [Flight Monitor](https://github.com/GMonroi/flight-monitor)

I build **internal developer platforms (IDPs)** that let teams run infrastructure tasks on demand. I’ve worked in financial services since 2019, starting in production support and moving into software delivery and platform engineering.

At **Red Hat Summit São Paulo**, I showed how we connected an IDP to Ansible. Developers choose an operation in the portal and supply the inputs. The platform runs the playbook for them.

I also work on **AI integrations for IT operations**. An agent can interpret a request. I design the platform to check permissions, validate the proposed action and record what ran.

## Engineering focus

| Area | What I build and operate |
| :--- | :--- |
| Developer experience | Build self-service workflows with Backstage, Python and Go. |
| Cloud infrastructure | Provision resources on Azure and AWS with Terraform and automate operations with Ansible. |
| Delivery | Build CI/CD pipelines in Azure DevOps and manage Kubernetes deployments with Flux. |
| Observability | Track application and infrastructure health with Dynatrace, Grafana and Zabbix. |

**Verified credentials** &nbsp; [AWS Certified Cloud Practitioner](https://www.credly.com/badges/1f7647e4-188d-4347-8784-1c658ff37d25/public_url) &nbsp; · &nbsp; [HashiCorp Certified Terraform Associate (003)](https://www.credly.com/badges/3058eaac-d32f-4abe-a6dd-2dfeb7ab2524/linked_in_profile)

## Selected projects

### [Flight Monitor](https://github.com/GMonroi/flight-monitor)

I built a fare tracker for travelers with flexible dates. It compares round trips with separate tickets and sends alerts through Telegram or Discord when a fare drops below a chosen price.

To avoid a database call for every destination, the [history module](https://github.com/GMonroi/flight-monitor/blob/b6920f406cb18c2553ea80963a4a9ab4e0a7b290/history.py#L732) fetches the records in **one SQL query**. The [FastAPI service](https://github.com/GMonroi/flight-monitor/blob/b6920f406cb18c2553ea80963a4a9ab4e0a7b290/server.py#L767-L811) reuses the results when assembling the price dashboard.

`Python` `FastAPI` `TypeScript` `React` `Turso` `Docker`

### GamesHub

I co-developed a browser-based party game platform. A TV shows the shared game board, and players use their phones as controllers. They join by scanning a QR code or entering a four-letter room code. The source code is private.

`TypeScript` `React` `Node.js` `Colyseus`

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GMonroi/GMonroi/svg/contribuicoes-dark.svg">
  <img src="https://raw.githubusercontent.com/GMonroi/GMonroi/svg/contribuicoes-light.svg" alt="GitHub contributions over the last year, with weekly totals and active days over the last 12 weeks">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/GMonroi/GMonroi/svg/linguagens-dark.svg">
  <img src="https://raw.githubusercontent.com/GMonroi/GMonroi/svg/linguagens-light.svg" alt="Language distribution by bytes of code in my original public projects">
</picture>

<sub>Updated daily by [GitHub Actions](https://github.com/GMonroi/GMonroi/actions/workflows/atualizar-svg.yml). Language shares exclude forks and this profile repository.</sub>
