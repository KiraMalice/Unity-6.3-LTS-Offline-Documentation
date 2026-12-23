---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PickAllObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PickAllObjects.html"
source_sha256: c2ea6c5ebf9cc9b08af56595b003c08edb952883f2409ef5e500f9f18ccd5222
---

# [HandleUtility](HandleUtility.md).PickAllObjects

## Declaration

```csharp
public static void PickAllObjects(Vector2 position,
List<Object> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position in screen coordinates. The top-left of the window is (0,0), and the bottom-right is (Screen.width, Screen.height). |
| results | The output list to populate with all GameObjects at the specified position. |

### Description

Creates a list of all GameObjects under the specified position in screen coordinates.

`HandleUtility.PickAllObjects` must not be called during a repaint. In most cases, it is appropriate to call during [EventType.MouseDown](EventType.MouseDown.md) or [EventType.MouseUp](EventType.MouseUp.md). A common use would be to pick all GameObjects at the current cursor position.
