---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display.RelativeMouseAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display.RelativeMouseAt.html"
source_sha256: d7a800f5f12d65190867f6bca78972f3a38da13f83df691a6fdaba509494b786
---

# [Display](Display.md).RelativeMouseAt

## Declaration

```csharp
public static Vector3 RelativeMouseAt(Vector3 inputMouseCoordinates);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inputMouseCoordinates | Mouse Input Position as Coordinates. |

### Description

Query relative mouse coordinates.

RelativeMouseAt can be used to query relative mouse input coordinates and the screen in which Mouse Input is recorded. x, y returns the coordinates in relative space and z returns the screen in which Mouse Input is handled, returns [Vector3.zero](Vector3-zero.md) when Multiple Displays are not supported. Currently implemented for Windows and macOS Standalone players.
