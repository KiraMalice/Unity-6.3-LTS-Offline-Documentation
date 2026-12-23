---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.CommonUsages-primary2DAxisClick.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.CommonUsages-primary2DAxisClick.html"
source_sha256: e7a7153009c23732abd152986dc6db04bb41eb203a3481724c76ad4c7fe8fef9
---

# [CommonUsages](XR.CommonUsages.md).primary2DAxisClick

## Declaration

```csharp
public static InputFeatureUsage<bool> primary2DAxisClick;
```

### Description

Represents the primary 2D axis being clicked or otherwise depressed.

The primary 2D axis is the [Vector2](Vector2.md) input feature tagged with [CommonUsages.primary2DAxis](XR.CommonUsages-primary2DAxis.md). A click means that the user presses the thumbstick or touchpad inward, toward the body of the controller. Moving the thumbstick or touchpad to one side changes the value of [CommonUsages.primary2DAxis](XR.CommonUsages-primary2DAxis.md), but doesn't set this feature to true.
