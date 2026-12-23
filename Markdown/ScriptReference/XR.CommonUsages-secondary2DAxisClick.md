---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.CommonUsages-secondary2DAxisClick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.CommonUsages-secondary2DAxisClick.html"
source_sha256: 16e74300be5333c3ed83beb765d268745f763fc6481a5c65423d38f1a464b754
---

# [CommonUsages](XR.CommonUsages.md).secondary2DAxisClick

## Declaration

```csharp
public static InputFeatureUsage<bool> secondary2DAxisClick;
```

### Description

Represents the secondary 2D axis being clicked or otherwise depressed.

The secondary 2D axis is the [Vector2](Vector2.md) input feature tagged with [CommonUsages.secondary2DAxis](XR.CommonUsages-secondary2DAxis.md). A click means that the user presses the joystick or touchpad inward, toward the body of the controller. Moving the joystick or touchpad to one side changes the value of [CommonUsages.secondary2DAxis](XR.CommonUsages-secondary2DAxis.md), but doesn't set this feature to true.
