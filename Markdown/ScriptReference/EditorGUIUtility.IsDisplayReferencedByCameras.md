---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.IsDisplayReferencedByCameras.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.IsDisplayReferencedByCameras.html"
source_sha256: 600f49d5f1d4b6f64cf69027eee790fcb821502669d48ffa04aae260e8470826
---

# [EditorGUIUtility](EditorGUIUtility.md).IsDisplayReferencedByCameras

## Declaration

```csharp
public static bool IsDisplayReferencedByCameras(int displayIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| displayIndex | Display index. |

### Returns

**bool**
True if a camera will render to the display.

### Description

Check if any enabled camera can render to a particular display.
