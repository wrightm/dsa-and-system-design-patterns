# Lucene documentation map

Put together by Claude on 2026-12-13 at Michael's request. It is a map of what is in the Lucene repository, not his notes.

Every file linked here exists on `main` at commit `dc1202fded0`. The purposes come from file names and opening lines; not every file was read in full. Licence, notice and data files are left out, and so are some minor READMEs. Three files are on `main` but not at the `releases/lucene/10.6.1` tag (checked 2026-12-21): `AI_POLICY.md`, `dev-tools/README.md` and `dev-tools/aws-jmh/README.md`.

## Start here

| File | Purpose |
|---|---|
| [`README.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/README.md) | What Lucene is and how to get started |
| [`CONTRIBUTING.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/CONTRIBUTING.md) | Setting up, building and submitting changes |
| [`AI_POLICY.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/AI_POLICY.md) | Rules for using AI in contributions |
| [`SECURITY.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/SECURITY.md) | How to report vulnerabilities privately |

## Build and workflow

| File | Purpose |
|---|---|
| [`help/workflow.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/workflow.md), [`help/tests.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/tests.md) | Everyday commands and running tests |
| [`help/formatting.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/formatting.md), [`help/precommit.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/precommit.md), [`help/forbiddenApis.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/forbiddenApis.md) | Code style and checks |
| [`help/IDEs.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/IDEs.md), [`help/git.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/git.md), [`help/localSettings.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/localSettings.md), [`help/jvms.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/jvms.md) | Local set-up |
| [`help/dependencies.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/dependencies.md), [`help/regeneration.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/regeneration.md) | Dependencies and generated code |
| [`help/jmh.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/jmh.md), [`help/publishing.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/help/publishing.md) | Benchmarks; building distributions and publishing Maven artifacts |

## For maintainers

| File | Purpose |
|---|---|
| [`dev-docs/file-formats.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/dev-docs/file-formats.md) | Guidelines for designing index file formats (heap use, files, headers, checksums) |
| [`dev-docs/github-issues-howto.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/dev-docs/github-issues-howto.md) | Managing GitHub issues |
| [`dev-docs/working-between-major-versions.adoc`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/dev-docs/working-between-major-versions.adoc) | Switching between release branches |
| [`dev-docs/pmc-chair.adoc`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/dev-docs/pmc-chair.adoc) | Duties of the project chair |
| [`dev-tools/README.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/dev-tools/README.md), [`dev-tools/scripts/README.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/dev-tools/scripts/README.md) | Release and developer scripts |
| [`dev-tools/aws-jmh/README.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/dev-tools/aws-jmh/README.md) | Running benchmarks on AWS |

## For users and particular modules

| File | Purpose |
|---|---|
| [`lucene/CHANGES.txt`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/CHANGES.txt), [`lucene/MIGRATE.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/MIGRATE.md) | Release history and upgrade steps |
| [`lucene/SYSTEM_REQUIREMENTS.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/SYSTEM_REQUIREMENTS.md), [`lucene/JRE_VERSION_MIGRATION.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/JRE_VERSION_MIGRATION.md) | Java requirements and upgrade effects |
| [`lucene/backward-codecs/README.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/backward-codecs/README.md) | Keeping old indexes readable, and guidelines for format changes |
| [`lucene/facet/docs/FacetSets.adoc`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/facet/docs/FacetSets.adoc) | Multidimensional faceting |
| [`lucene/queryparser/docs/surround/README.txt`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/queryparser/docs/surround/README.txt) | Surround query syntax |
| [`lucene/luke/README.md`](https://github.com/apache/lucene/blob/dc1202fded06f154f5f4282dbc1356c67d38c9ac/lucene/luke/README.md) | Luke, the index inspection tool |

## API documentation

It is generated from Javadoc comments, `package-info.java` and `overview.html` files. The commands were not run for this page.

```bash
./gradlew -p lucene/core javadoc   # output: lucene/core/build/docs
./gradlew documentation            # output: lucene/documentation/build/site
```

## Design decisions

No decision records or design-proposal template were found in the checkout. The reasoning is in GitHub issues and pull requests, commit messages and the [`dev` mailing list](https://lucene.apache.org/core/discussion.html).
