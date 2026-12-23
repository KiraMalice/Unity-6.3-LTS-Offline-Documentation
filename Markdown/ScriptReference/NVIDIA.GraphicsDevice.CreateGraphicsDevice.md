---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.CreateGraphicsDevice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.CreateGraphicsDevice.html"
source_sha256: c09a47aee83e92aa39989d9567ab4df49dd55b006bb85880d6c6e30f467db3fe
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).CreateGraphicsDevice

## Declaration

```csharp
public static NVIDIA.GraphicsDevice CreateGraphicsDevice();
```

## Declaration

```csharp
public static NVIDIA.GraphicsDevice CreateGraphicsDevice(string projectID);
```

## Declaration

```csharp
public static NVIDIA.GraphicsDevice CreateGraphicsDevice(string projectID,
string appDir);
```

### Parameters

| Parameter | Description |
| --- | --- |
| projectID | The projectID of the Unity project. Only the first call to this function uses this ID. |
| appDir | Specifies the directory in which the NVIDIA DLLS are located at. When not used, the system will locate the DLLs right next to the executable of the editor. |

### Returns

**GraphicsDevice**
The Device API object to access NVIDIA features. If you call this function again, the function returns the same device, regardless of whether you pass in a different projectID.

### Description

Creates the main API object. Call this method only once in your application.

This function will instantiate the [GraphicsDevice](NVIDIA.GraphicsDevice.md). It's safe to execute at any point when the application is alive. Since the device is a direct representation of the hardware graphics card, this method returns the same device if you call it again. If you pass in an appDir or projectID, only the first call to this method instantiates the device object using these parameters.
