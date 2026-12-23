---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute-ctor.html"
source_sha256: 9b0be4fae61fa3824d4ec65a1d64965fda8f1ac04cc8101df6f4a7a749b3c224
---

# AdaptivePerformanceSupportedBuildTargetAttribute Constructor

## Declaration

```csharp
public AdaptivePerformanceSupportedBuildTargetAttribute(BuildTargetGroup buildTargetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroup | Build Target Group that will be supported. |

### Description

Constructor for attribute. We assume that all build targets for this group will be supported.

---

## Declaration

```csharp
public AdaptivePerformanceSupportedBuildTargetAttribute(BuildTargetGroup buildTargetGroup,
BuildTarget[] buildTargets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTargetGroup | Build Target Group that will be supported. |
| buildTargets | The set of build targets of Build Target Group that will be supported. |

### Description

Constructor for attribute
