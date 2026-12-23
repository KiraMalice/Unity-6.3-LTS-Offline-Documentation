---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StatusQueryOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StatusQueryOptions.html"
source_sha256: dba6f4f761b1b721a46087325d1ec841b5f5316db85d519ea0452bca5b49abdd
---

# StatusQueryOptions

enumeration

## Declaration

```csharp

```

### Description

Options for querying the version control system status of a file.

Additional resources: [AssetDatabase.IsOpenForEdit](AssetDatabase.IsOpenForEdit.md), [AssetDatabase.IsMetaFileOpenForEdit](AssetDatabase.IsMetaFileOpenForEdit.md).

### Properties

| Property | Description |
| --- | --- |
| [ForceUpdate](StatusQueryOptions.ForceUpdate.md) | Force a refresh of the version control system status of the file. This is slow but accurate. |
| [UseCachedIfPossible](StatusQueryOptions.UseCachedIfPossible.md) | This option sets the status query to first use the latest valid version control system status of the file and query for a valid status synchronously if otherwise. |
| [UseCachedAsync](StatusQueryOptions.UseCachedAsync.md) | This option sets the status query to first use the latest valid version control system status of the file and query for a valid status asynchronously if otherwise. |
