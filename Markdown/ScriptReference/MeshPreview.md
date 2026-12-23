---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshPreview.html"
source_sha256: 30564e2d1e415bbdb014efdd7dd8c568b44225c2629313f91cc5c2a1e0d70c3a
---

# MeshPreview

class in
UnityEditor

## Declaration

```csharp

```

### Description

Use this class to render an interactive preview of a mesh.

Use this class from an [ObjectPreview](ObjectPreview.md) or [Editor.OnPreviewGUI](Editor.OnPreviewGUI.md) to render an interactive mesh preview.

### Properties

| Property | Description |
| --- | --- |
| [mesh](MeshPreview-mesh.md) | The Mesh to display in the preview space. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MeshPreview](MeshPreview-ctor.md) | Creates a new MeshPreview instance with a Mesh target. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](MeshPreview.Dispose.md) | Releases allocated resources associated with this object. |
| [OnPreviewGUI](MeshPreview.OnPreviewGUI.md) | Call this from an Editor.OnPreviewGUI or ObjectPreview.OnPreviewGUI to draw a mesh preview. |
| [OnPreviewSettings](MeshPreview.OnPreviewSettings.md) | Call this from Editor.OnPreviewSettings or ObjectPreview.OnPreviewSettings to draw additional settings related to the mesh preview. |
| [RenderStaticPreview](MeshPreview.RenderStaticPreview.md) | Creates a texture preview to override Editor.RenderStaticPreview. The current mesh will be drawn. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetInfoString](MeshPreview.GetInfoString.md) | Returns a short summary of the Mesh attributes (ex, does this mesh contain positions, normals, tangents, etc...). |
