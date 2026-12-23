---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GetAllCameras.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GetAllCameras.html"
source_sha256: d868e119a39ebed9b075f4c7c6422d952bec30e67d2257e6f8827c2fc7fe1d5f
---

# [Camera](Camera.md).GetAllCameras

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static int GetAllCameras(Camera[] cameras);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cameras | An array to be filled up with cameras currently in the Scene. |

### Description

Fills an array of Camera with the current cameras in the Scene, without allocating a new array.

The passed in array needs to be of minimum size of `allCamerasCount` .
When the array size is larger than the `allCamerasCount` value, only the first elements
up to allCamerasCount will be filled up. When the array size is smaller than the
`allCamerasCount` value, an argument exception is thrown. When the array argument
passed in is null, this call will throw a nullreference exception.  
  
The return value indicates how many cameras are saved in the array.
