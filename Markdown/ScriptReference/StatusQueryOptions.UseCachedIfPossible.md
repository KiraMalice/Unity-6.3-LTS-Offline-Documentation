---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StatusQueryOptions.UseCachedIfPossible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StatusQueryOptions.UseCachedIfPossible.html"
source_sha256: a78a2d30a6fff9d03cf9e5e06c17a664333015bf5f67d707ca8eafbb1f838d8b
---

# [StatusQueryOptions](StatusQueryOptions.md).UseCachedIfPossible

## Declaration

```csharp

```

### Description

This option sets the status query to first use the latest valid version control system status of the file and query for a valid status synchronously if otherwise.

A synchronous query does not return a value until the VCS system responds. This can cause significant delays especially when the VCS is server controlled. It is better to use [StatusQueryOptions.UseCachedAsync](StatusQueryOptions.UseCachedAsync.md) for an asynchronous query in that situation.  
  
Additional resources: [AssetDatabase.IsOpenForEdit](AssetDatabase.IsOpenForEdit.md), [AssetDatabase.IsMetaFileOpenForEdit](AssetDatabase.IsMetaFileOpenForEdit.md).
