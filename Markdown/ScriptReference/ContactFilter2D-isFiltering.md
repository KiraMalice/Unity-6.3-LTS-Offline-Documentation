---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D-isFiltering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D-isFiltering.html"
source_sha256: 0fb7278c489e3e33a6114fdd34b458cebc71f5bbff9d00d8bc65381086dae306
---

# [ContactFilter2D](ContactFilter2D.md).isFiltering

## Declaration

```csharp
public bool isFiltering;
```

### Description

Given the current state of the contact filter, determine whether it would filter anything.

This property checks the following properties and returns true, indicating filtering is enabled; [useTriggers](ContactFilter2D-useTriggers.md), [useLayerMask](ContactFilter2D-useLayerMask.md), [useDepth](ContactFilter2D-useDepth.md) and [useNormalAngle](ContactFilter2D-useNormalAngle.md).
