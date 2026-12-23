---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnwrapParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnwrapParam.html"
source_sha256: c12fdab0f59ad6c557018af24a43bcffe8265d6f87aa511103ecff91e59cb751
---

# UnwrapParam

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Unwrapping settings.

Allows you control over the parameters of the automatic UV [Unwrapping](Unwrapping.md) feature. Use this if you want to override the default unwrap settings.

### Properties

| Property | Description |
| --- | --- |
| [angleError](UnwrapParam-angleError.md) | Maximum allowed angle distortion (0..1). |
| [areaError](UnwrapParam-areaError.md) | Maximum allowed area distortion (0..1). |
| [hardAngle](UnwrapParam-hardAngle.md) | This angle (in degrees) or greater between triangles will cause seam to be created. |
| [packMargin](UnwrapParam-packMargin.md) | How much uv-islands will be padded. |

### Static Methods

| Method | Description |
| --- | --- |
| [SetDefaults](UnwrapParam.SetDefaults.md) | Will set default values for params. |
