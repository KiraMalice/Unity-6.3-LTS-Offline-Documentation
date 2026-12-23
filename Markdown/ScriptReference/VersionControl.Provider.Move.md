---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.Move.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.Move.html"
source_sha256: 98ce97408c88da2e800d9d5c0803971e89a3e0724ef9ba3a1208d28dbd8c8d55
---

# [Provider](VersionControl.Provider.md).Move

## Declaration

```csharp
public static VersionControl.Task Move(string from,
string to);
```

### Parameters

| Parameter | Description |
| --- | --- |
| from | Path to the source asset. |
| to | Path to the destination. |

### Description

Uses the version control plugin to move an asset from one path to another.

Do note that the source asset will be deleted and a new copy will be created in the destination. This will be reflected in the same manner in the outgoing changelist.  
  
Also, after this operation is completed, Asset Database is not refreshed automatically. It can be updated by calling [AssetDatabase.Refresh](AssetDatabase.Refresh.md).
