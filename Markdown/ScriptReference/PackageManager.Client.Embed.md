---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.Embed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.Embed.html"
source_sha256: b8e6ae0fda48a9bdfd63fc0ef4e49782badb016414456bc893990a25a4c19275
---

# [Client](PackageManager.Client.md).Embed

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static PackageManager.Requests.EmbedRequest Embed(string packageName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packageName | The name of the package to embed. This package must be a direct dependency of the project. `ArgumentException` is thrown if `packageName` is `null` or empty. |

### Returns

**EmbedRequest**
An [EmbedRequest](PackageManager.Requests.EmbedRequest.md) instance, which you can use to get the [PackageInfo](PackageManager.PackageInfo.md) representing the embedded package from the `EmbedRequest.Result` property.

### Description

[Embeds](../Manual/upm-embed.md) a package inside the project.

The Package Manager makes a copy of the original package inside the `Packages` folder of the project. All files inside that package become writable.  
  
 `Embed()` is an asynchronous operation. Before the operation is complete, you can use the `EmbedRequest` instance to monitor the asynchronous operation.  
  
   
**Note:** Make sure any other Client operations have completed before calling this method. For more information, see the note on the [Client](PackageManager.Client.md) class reference page.
