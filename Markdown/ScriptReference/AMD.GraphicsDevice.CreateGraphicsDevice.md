---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.GraphicsDevice.CreateGraphicsDevice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.GraphicsDevice.CreateGraphicsDevice.html"
source_sha256: 67e4e9c3908a07b5551fb6d6fa956150d6bf5dc8b17388fc6339c43d4e3f2216
---

# [GraphicsDevice](AMD.GraphicsDevice.md).CreateGraphicsDevice

## Declaration

```csharp
public static AMD.GraphicsDevice CreateGraphicsDevice();
```

### Returns

**GraphicsDevice**
The Device API object to access AMD features. If you call this function again, the function returns the same device.

### Description

Creates the main API object. Call this method only once in your application.
