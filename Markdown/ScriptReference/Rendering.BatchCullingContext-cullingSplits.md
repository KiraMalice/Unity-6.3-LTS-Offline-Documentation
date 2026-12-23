---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingContext-cullingSplits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingContext-cullingSplits.html"
source_sha256: bc2c6ccbe708d8421209a4f1d9b3489ea2c57e14c209bc71c48738349aa641de
---

# [BatchCullingContext](Rendering.BatchCullingContext.md).cullingSplits

## Declaration

```csharp
public NativeArray<CullingSplit> cullingSplits;
```

### Description

The array of [CullingSplit](Rendering.CullingSplit.md) structs.

A Camera and a Spot Light have one culling split. A Point Light has six splits, one split per cubemap face. Directional Lights have 1-4 splits depending on their shadow cascade count.
