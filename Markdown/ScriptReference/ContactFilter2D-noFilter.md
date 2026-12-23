---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-noFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-noFilter.html"
source_sha256: a3e5b88176b65e5ea784c7f1cc3d8da35cd6f8cfe6a3a1704f1243cf6ced7fc6
---

# [ContactFilter2D](ContactFilter2D.md).noFilter

## Declaration

```csharp
public static ContactFilter2D noFilter;
```

### Description

Returns a new contact filter with a state where it will not filter any contacts.

The returned filter has the following state:

- [useTriggers](ContactFilter2D-useTriggers.md) = `true`
- [useLayerMask](ContactFilter2D-useLayerMask.md) = `false`
- [layerMask](ContactFilter2D-layerMask.md) = [Physics2D.AllLayers](Physics2D.AllLayers.md)

- [useDepth](ContactFilter2D-useDepth.md) = `false`
- [useOutsideDepth](ContactFilter2D-useOutsideDepth.md) = `false`
- [minDepth](ContactFilter2D-minDepth.md) = -[Mathf.Infinity](Mathf.Infinity.md)
- [maxDepth](ContactFilter2D-maxDepth.md) = [Mathf.Infinity](Mathf.Infinity.md)

- [useNormalAngle](ContactFilter2D-useNormalAngle.md) = `false`
- [useOutsideNormalAngle](ContactFilter2D-useOutsideNormalAngle.md) = `false`
- [minNormalAngle](ContactFilter2D-minNormalAngle.md) = `0.0f`
- [maxNormalAngle](ContactFilter2D-maxNormalAngle.md) = [ContactFilter2D.NormalAngleUpperLimit](ContactFilter2D.NormalAngleUpperLimit.md).
