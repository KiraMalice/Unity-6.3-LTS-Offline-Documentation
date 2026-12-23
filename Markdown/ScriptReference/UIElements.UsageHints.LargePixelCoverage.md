---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UsageHints.LargePixelCoverage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UsageHints.LargePixelCoverage.html"
source_sha256: 7b01a036a27d89adbd834cb8c3099f8388ecea4f9702127a3892931951c90242
---

# [UsageHints](UIElements.UsageHints.md).LargePixelCoverage

## Declaration

```csharp

```

### Description

Optimizes rendering of a VisuaElement that covers a large pixel area on screen.

The renderer will break the batch and render this element using a specialized shader.
Breaking a batch decreases CPU performance but the specialized shader achieves better GPU performance. Set this usage hint on large
VisualElements that have a significant impact on GPU performance.
