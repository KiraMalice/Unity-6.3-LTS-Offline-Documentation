---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.ShowIconPicker.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.ShowIconPicker.html"
source_sha256: 12d02d44bbd4ea56172dfb2449ccdf95d3f55b2835180eb3ac09ef5875ed4bed
---

# [SearchUtils](Search.SearchUtils.md).ShowIconPicker

## Declaration

```csharp
public static void ShowIconPicker(Action<Texture2D,bool> iconSelectedHandler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| iconSelectedHandler | Select handler invoked if the user selects an icon. |

### Description

Opens a search picker to select an icon.

In example, this API is used to select search query icons. This API try to filter out texture that would be suitable as an icon.
