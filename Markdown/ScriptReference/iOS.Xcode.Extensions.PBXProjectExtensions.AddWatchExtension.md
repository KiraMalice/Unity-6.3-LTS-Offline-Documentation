---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.Extensions.PBXProjectExtensions.AddWatchExtension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.Extensions.PBXProjectExtensions.AddWatchExtension.html"
source_sha256: a96a8d5fd966c24b0959edfcee62261943b9e732ff9f8a8d0a334eb3ba62b761
---

# [PBXProjectExtensions](iOS.Xcode.Extensions.PBXProjectExtensions.md).AddWatchExtension

## Declaration

```csharp
public static string AddWatchExtension(iOS.Xcode.PBXProject proj,
string mainTarget,
string name,
string bundleId,
string infoPlistPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| proj | The implicit `this` parameter for the extension method. |
| mainTarget | The GUID of the main target to link the watch extension to. |
| name | The name of the watch extension. |
| bundleId | The bundle ID of the watch extension. This bundle ID must include the bundle ID that is later used for watch app as a prefix. That is, the structure of the ID is as follows: watchAppBundleId + ".a\_subdomain". |
| infoPlistPath | Path to the watch extension Info.plist document. |

### Returns

**string**
The GUID of the new target.

### Description

Creates a watch extension.
