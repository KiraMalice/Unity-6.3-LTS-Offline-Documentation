---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SketchUpImportCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SketchUpImportCamera.html"
source_sha256: dc6e97d358a460d4af98229ebbb7e0aec50a1e353ee71b98f9eaa64b0106f525
---

# SketchUpImportCamera

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Structure to hold camera data extracted from a SketchUp file.

When importing a SketchUp file, Unity retrieves the current camera view the file is saved with and the camera view of all the scenes in the SketchUp file. The camera data of each Scene is stored in [SketchUpImportScene](SketchUpImportScene.md)  
  
This can be extracted later from [SketchUpImporter](SketchUpImporter.md).

### Properties

| Property | Description |
| --- | --- |
| [aspectRatio](SketchUpImportCamera-aspectRatio.md) | Aspect ratio of the camera. |
| [farPlane](SketchUpImportCamera-farPlane.md) | The near clipping plane distance. |
| [fieldOfView](SketchUpImportCamera-fieldOfView.md) | Field of view of the camera. |
| [isPerspective](SketchUpImportCamera-isPerspective.md) | Indicate if the camera is using a perspective or orthogonal projection. |
| [lookAt](SketchUpImportCamera-lookAt.md) | The position the camera is looking at. |
| [nearPlane](SketchUpImportCamera-nearPlane.md) | The far clipping plane distance. |
| [orthoSize](SketchUpImportCamera-orthoSize.md) | The orthogonal projection size of the camera. This value only make sense if SketchUpImportCamera.isPerspective is false. |
| [position](SketchUpImportCamera-position.md) | The position of the camera. |
| [up](SketchUpImportCamera-up.md) | Up vector of the camera. |
