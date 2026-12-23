---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PickRectObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PickRectObjects.html"
source_sha256: 90c82ab730a9b2f2aa742c40df45412a8eb8f88c853f688cecdb1a5a1b15cb57
---

# [HandleUtility](HandleUtility.md).PickRectObjects

## Declaration

```csharp
public static GameObject[] PickRectObjects(Rect rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | A screen rectangle specified with pixel coordinates. |

### Description

Pick GameObjects that lie within a specified screen rectangle.

This is useful for implementing multi-select tools that allow the user to drag a rectangle around the desired objects.
