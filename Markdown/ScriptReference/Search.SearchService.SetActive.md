---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.SetActive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.SetActive.html"
source_sha256: 9429daf0f4d54a5d0a0ff40e25d851cf442d56f4ab2c3fe086a30a40445202fe
---

# [SearchService](Search.SearchService.md).SetActive

## Declaration

```csharp
public static void SetActive(string providerId,
bool active);
```

### Parameters

| Parameter | Description |
| --- | --- |
| providerId | Search provider ID to activate or deactivate. |
| active | Activation state. |

### Description

Activates or deactivates a search provider. Call Refresh after this to take effect on the next search.
