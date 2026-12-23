---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BackgroundPropertyHelper.ResolveUnityBackgroundScaleMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BackgroundPropertyHelper.ResolveUnityBackgroundScaleMode.html"
source_sha256: fe0236c268bb3fa569076051d7cea9cd697d6907d0aeb57be29f081e85b17ba7
---

# [BackgroundPropertyHelper](UIElements.BackgroundPropertyHelper.md).ResolveUnityBackgroundScaleMode

## Declaration

```csharp
public static ScaleMode ResolveUnityBackgroundScaleMode(UIElements.BackgroundPosition backgroundPositionX,
UIElements.BackgroundPosition backgroundPositionY,
UIElements.BackgroundRepeat backgroundRepeat,
UIElements.BackgroundSize backgroundSize,
out bool valid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| backgroundPositionX | The X BackgroundPosition to resolve. |
| backgroundPositionY | The Y BackgroundPosition to resolve. |
| backgroundRepeat | The BackgroundRepeat to resolve. |
| backgroundSize | The BackgroundSize to resolve. |
| valid | Indicates whether the background properties resolve to a valid ScaleMode. |

### Returns

**ScaleMode**
ScaleMode.

### Description

Resolves the background properties to a valid ScaleMode.
