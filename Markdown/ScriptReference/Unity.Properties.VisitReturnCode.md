---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.VisitReturnCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.VisitReturnCode.html"
source_sha256: 2159ea52f445b8dab1ef16fce7b5dccae8f295832eeaca5d933bd50f128f294f
---

# VisitReturnCode

enumeration

## Declaration

```csharp

```

### Description

Internal return code used during path visitation.

### Properties

| Property | Description |
| --- | --- |
| [Ok](Unity.Properties.VisitReturnCode.Ok.md) | The visitation resolved successfully. |
| [NullContainer](Unity.Properties.VisitReturnCode.NullContainer.md) | The container being visited was null. |
| [InvalidContainerType](Unity.Properties.VisitReturnCode.InvalidContainerType.md) | The given container type is not valid for visitation. |
| [MissingPropertyBag](Unity.Properties.VisitReturnCode.MissingPropertyBag.md) | No property bag was found for the given container type. |
| [InvalidPath](Unity.Properties.VisitReturnCode.InvalidPath.md) | Failed to resolve some part of the path (e.g. Name, Index or Key). |
| [InvalidCast](Unity.Properties.VisitReturnCode.InvalidCast.md) | Failed to reinterpret the target value as the requested type. |
| [AccessViolation](Unity.Properties.VisitReturnCode.AccessViolation.md) | Failed to set value at path because it is read-only. |
