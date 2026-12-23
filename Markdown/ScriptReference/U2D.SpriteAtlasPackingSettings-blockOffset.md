---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasPackingSettings-blockOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasPackingSettings-blockOffset.html"
source_sha256: 04b633f8a9632bd4793831aee204047af1beb6bd6e2077e6768f63310b022eb1
---

# [SpriteAtlasPackingSettings](U2D.SpriteAtlasPackingSettings.md).blockOffset

## Declaration

```csharp
public int blockOffset;
```

### Description

Block offset to use while packing.

To avoid compression artifacts in certain texture compression formats, pixels of each Sprite in the Sprite Atlas cannot share a block (block size is determined by the Block Offset).
