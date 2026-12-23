---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.ResolvePickingCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.ResolvePickingCallback.html"
source_sha256: 3f8a9d29ab11f6e09a734d009b98c57130a893779ca29ce99ffdaa46b72bc035
---

# [HandleUtility](HandleUtility.md).ResolvePickingCallback

## Declaration

```csharp
public delegate Object ResolvePickingCallback(int localPickingIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPickingIndex | The 0-based index that specifies what picking index was selected. |

### Description

The delegate type to return from [RenderPickingCallback](HandleUtility.RenderPickingCallback.md) through the [RenderPickingResult.resolver](RenderPickingResult-resolver.md) member.

Additional resources: [RenderPickingResult](RenderPickingResult.md).
