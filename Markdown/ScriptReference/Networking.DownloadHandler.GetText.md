---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.GetText.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.GetText.html"
source_sha256: 0c4768441f97b2d143fd843ae4469844401658c94aba2dfd6e987f6676b8b314
---

# [DownloadHandler](Networking.DownloadHandler.md).GetText

## Declaration

```csharp
protected string GetText();
```

### Returns

**string**
String to return as the return value of the text property.

### Description

Callback, invoked when the text property is accessed.

The return value of this method will be returned as the value of the data property.  
  
This method will be invoked on the main thread.  
  
If not overridden, the default behavior of this callback is to call GetData. If GetData returns `null` or an empty string, then this method will return `null` or an empty string (respectively). Otherwise, this method will decode the byte array returned from GetData as a UTF8 string and return the decoded string.
