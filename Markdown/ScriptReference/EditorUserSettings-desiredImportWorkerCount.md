---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserSettings-desiredImportWorkerCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserSettings-desiredImportWorkerCount.html"
source_sha256: 7accdf723d38ce957772eb416d8a89c219e113b42b4c08f8926c9d0c7df7fef1
---

# [EditorUserSettings](EditorUserSettings.md).desiredImportWorkerCount

## Declaration

```csharp
public static int desiredImportWorkerCount;
```

### Description

The desired number of processes to use when importing assets, during an Asset Database refresh.

The actual count of running worker processes may be higher or lower, but the asset pipeline aims to achieve this number of worker processes when possible. When this setting is initialized upon project creation it defaults to a percentage of logical cores as specified in the Editor preferences.
