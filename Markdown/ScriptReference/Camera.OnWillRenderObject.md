---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.OnWillRenderObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.OnWillRenderObject.html"
source_sha256: 6f28a5b3f8ea7328035551479b99d716a3d284ad80dbbde1d1ca91d2415c67fd
---

# [Camera](Camera.md).OnWillRenderObject()

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Description

OnWillRenderObject is called for each camera if the object is visible.

This function is called if the object is deemed visible from the current camera after the culling process.
The method is useful if you need a preparation step for every camera that is rendering the object.
One example of this is rendering reflection onto a render texture.
The reflection will be different for every camera's view point, and needs to be rendered before the original object.
If the object gets culled away by a given camera, the reflections for that object will be skipped.
For usage in a proper context, see the script `Water.cs` in *Assets->Import Package->Effects*.  
  
Note that `Camera.current` will be set to the camera that will render the object.
Also, this is called multiple times per frame.
