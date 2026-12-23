---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.GetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.GetData.html"
source_sha256: ced7fe0d677d2e73dc79ac44ed7963e4a384a4b30714c2b490a69fe9084e8426
---

# [DownloadHandler](Networking.DownloadHandler.md).GetData

## Declaration

```csharp
protected byte[] GetData();
```

### Returns

**byte[]**
Byte array to return as the value of the data property.

### Description

Callback, invoked when the data property is accessed.

The return value of this method will be returned as the value of the data property.  
  
This method will be invoked on the main thread.  
  
If not overridden, the default behavior of this callback is to return `null`.
