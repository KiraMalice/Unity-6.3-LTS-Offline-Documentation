---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-streamingMipmapsMemoryBudget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-streamingMipmapsMemoryBudget.html"
source_sha256: deca2a531e38882f4152268bd4b6f456d2b8f2ec20886f146f54e85b8033dc72
---

# [QualitySettings](QualitySettings.md).streamingMipmapsMemoryBudget

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static float streamingMipmapsMemoryBudget;
```

### Description

The total amount of memory (in megabytes, or in bytes, depending on your platform) to be used by streaming and non-streaming textures.

Non-streaming textures will always be loaded at the largest mipmap level (even if that exceeds the budget). Streaming textures will pick the smallest mipmap level possible to try to hit the memory budget.
