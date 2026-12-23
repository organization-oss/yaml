# Repository map

The live taxonomy is **39 public repositories** because `package-ui` still
exists. The target is **38 public repositories** after `package-ui` is deleted;
the new language repositories are live.

## Final inventory

| Section | Repositories |
| --- | --- |
| Applications (5) | `devops`, `lottery`, `news`, `stocks`, `wiki` |
| Games (3) | `crosswords`, `logic-grid`, `sudoku` |
| Contracts (5) | `graphql`, `json`, `protobuf`, `sql`, `wit` |
| Languages and formats (24) | `assembly`, `c`, `cpp`, `csharp`, `css`, `docker`, `go`, `haskell`, `html`, `java`, `kotlin`, `lua`, `markdown`, `prolog`, `python`, `ruby`, `rust`, `shell`, `swift`, `terraform`, `typescript`, `wat`, `yaml`, `zig` |
| Meta (1) | `gardusi-gustavo` |
| Private (1) | `private` |

## Already renamed

| Old | Live |
| --- | --- |
| `proto` | `protobuf` |
| `package-cpp` | `cpp` |
| `package-cs` | `csharp` |
| `package-docker` | `docker` |
| `package-go` | `go` |
| `package-java` | `java` |
| `package-lua` | `lua` |
| `package-md` | `markdown` |
| `package-python` | `python` |
| `package-rb` | `ruby` |
| `package-rs` | `rust` |
| `package-sh` | `shell` |
| `package-swift` | `swift` |
| `package-terraform` | `terraform` |
| `package-ts` | `typescript` |
| `package-wat` | `wat` |
| `package-yml` | `yaml` |
| `package-zig` | `zig` |

## New repositories

| Repository | Contents |
| --- | --- |
| `html` | structural HTML partials split from `package-ui` |
| `css` | tokens, reset, layout, utilities, and components split from `package-ui` |
| `assembly` | x86-64 GNU assembly reference |
| `c` | C17 library and tests |
| `prolog` | SWI-Prolog knowledge base and PLUnit tests |
| `haskell` | GHC library and tests |
| `kotlin` | Kotlin translation of the Java surface with bidirectional JVM interop |

All seven are created and pushed under `~/github/languages/`:

```text
html css assembly c prolog haskell kotlin
```

## Repositories to delete

| Repository | Reason |
| --- | --- |
| `package-ui` | split into `html` and `css` |

Already deleted:

```text
database-devops database-lottery database-news database-stocks database-wiki
package-elixir package-kotlin package-php package-scala
contract-openapi
```

## Audit

- 39 public repositories live; 38 after `package-ui` is deleted;
- three event callers per consumer;
- zero schedules;
- no personal access tokens;
- `json/governance/repos.json` is the source of truth.

## Build formats

Maven XML, Gradle Groovy DSL, Gradle Kotlin DSL, TOML, and Bazel configure a
language repository; they do not get their own repository. The Java repository
holds the Maven and Gradle examples.
