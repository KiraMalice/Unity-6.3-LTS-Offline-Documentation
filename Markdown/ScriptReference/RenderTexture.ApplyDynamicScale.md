---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.ApplyDynamicScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.ApplyDynamicScale.html"
source_sha256: e2b381589bd70413b4dd0ffbbc6a932d18fe073e06477394ed34ceab62d216b8
---

# [RenderTexture](RenderTexture.md).ApplyDynamicScale

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public void ApplyDynamicScale();
```

### Description

Applies the [Dynamic Resolution system](../Manual/DynamicResolution.md) scale.

If a render texture has the [useDynamicScaleExplicit](RenderTexture-useDynamicScaleExplicit.md) flag set, then the dynamic resolution scale is applied. Otherwise, the call is ignored.
