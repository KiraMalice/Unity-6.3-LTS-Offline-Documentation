---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StatusQueryOptions.UseCachedAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StatusQueryOptions.UseCachedAsync.html"
source_sha256: 90071dc152e989c2f48726bda67b38cd9327e2a4a74df963ab367309f0667771
---

# [StatusQueryOptions](StatusQueryOptions.md).UseCachedAsync

## Declaration

```csharp

```

### Description

This option sets the status query to first use the latest valid version control system status of the file and query for a valid status asynchronously if otherwise.

Note that [AssetDatabase.IsOpenForEdit](AssetDatabase.IsOpenForEdit.md) and [AssetDatabase.IsMetaFileOpenForEdit](AssetDatabase.IsMetaFileOpenForEdit.md) returns false while a query is in progress as the VCS status is still unknown.  
  
Additional resources: [AssetDatabase.IsOpenForEdit](AssetDatabase.IsOpenForEdit.md), [AssetDatabase.IsMetaFileOpenForEdit](AssetDatabase.IsMetaFileOpenForEdit.md).
