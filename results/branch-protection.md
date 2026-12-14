# Darnit branch protection FAILs, checked as a non-admin

| Verdict | FAILs |
|---|---|
| cannot be known without admin access (classic protection is on) | 25 |
| right (nothing protects the branch) | 12 |
| right (classic protection is off, rulesets lack the rule) | 4 |

| Repo | Branch | Control | protected | protection.enabled | Verdict |
|---|---|---|---|---|---|
| celery/celery | main | OSPS-AC-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| celery/celery | main | OSPS-AC-03.02 | True | True | cannot be known without admin access (classic protection is on) |
| celery/celery | main | OSPS-QA-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| celery/celery | main | OSPS-QA-07.01 | True | True | cannot be known without admin access (classic protection is on) |
| encode/httpx | master | OSPS-AC-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| encode/httpx | master | OSPS-AC-03.02 | True | True | cannot be known without admin access (classic protection is on) |
| encode/httpx | master | OSPS-QA-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| encode/httpx | master | OSPS-QA-07.01 | True | True | cannot be known without admin access (classic protection is on) |
| expressjs/express | master | OSPS-AC-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| expressjs/express | master | OSPS-AC-03.02 | True | True | cannot be known without admin access (classic protection is on) |
| expressjs/express | master | OSPS-QA-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| expressjs/express | master | OSPS-QA-07.01 | True | True | cannot be known without admin access (classic protection is on) |
| fastify/fastify | main | OSPS-QA-03.01 | True | False | right (classic protection is off, rulesets lack the rule) |
| pallets/flask | main | OSPS-AC-03.01 | True | False | right (classic protection is off, rulesets lack the rule) |
| pallets/flask | main | OSPS-QA-03.01 | True | False | right (classic protection is off, rulesets lack the rule) |
| pallets/flask | main | OSPS-QA-07.01 | True | False | right (classic protection is off, rulesets lack the rule) |
| pinojs/pino | main | OSPS-AC-03.01 | False | False | right (nothing protects the branch) |
| pinojs/pino | main | OSPS-AC-03.02 | False | False | right (nothing protects the branch) |
| pinojs/pino | main | OSPS-QA-03.01 | False | False | right (nothing protects the branch) |
| pinojs/pino | main | OSPS-QA-07.01 | False | False | right (nothing protects the branch) |
| psf/black | main | OSPS-AC-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| psf/black | main | OSPS-AC-03.02 | True | True | cannot be known without admin access (classic protection is on) |
| psf/black | main | OSPS-QA-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| psf/black | main | OSPS-QA-07.01 | True | True | cannot be known without admin access (classic protection is on) |
| psf/requests | main | OSPS-AC-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| psf/requests | main | OSPS-AC-03.02 | True | True | cannot be known without admin access (classic protection is on) |
| psf/requests | main | OSPS-QA-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| psf/requests | main | OSPS-QA-07.01 | True | True | cannot be known without admin access (classic protection is on) |
| pydantic/pydantic | main | OSPS-QA-07.01 | True | True | cannot be known without admin access (classic protection is on) |
| remy/nodemon | main | OSPS-AC-03.01 | False | False | right (nothing protects the branch) |
| remy/nodemon | main | OSPS-AC-03.02 | False | False | right (nothing protects the branch) |
| remy/nodemon | main | OSPS-QA-03.01 | False | False | right (nothing protects the branch) |
| remy/nodemon | main | OSPS-QA-07.01 | False | False | right (nothing protects the branch) |
| scrapy/scrapy | master | OSPS-AC-03.01 | False | False | right (nothing protects the branch) |
| scrapy/scrapy | master | OSPS-AC-03.02 | False | False | right (nothing protects the branch) |
| scrapy/scrapy | master | OSPS-QA-03.01 | False | False | right (nothing protects the branch) |
| scrapy/scrapy | master | OSPS-QA-07.01 | False | False | right (nothing protects the branch) |
| yargs/yargs | main | OSPS-AC-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| yargs/yargs | main | OSPS-AC-03.02 | True | True | cannot be known without admin access (classic protection is on) |
| yargs/yargs | main | OSPS-QA-03.01 | True | True | cannot be known without admin access (classic protection is on) |
| yargs/yargs | main | OSPS-QA-07.01 | True | True | cannot be known without admin access (classic protection is on) |
