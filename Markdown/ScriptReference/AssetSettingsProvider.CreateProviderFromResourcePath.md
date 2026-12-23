---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetSettingsProvider.CreateProviderFromResourcePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetSettingsProvider.CreateProviderFromResourcePath.html"
source_sha256: 9d452c6e86ac339abca360a83fcbe1cf613f60db1312a81ee57f41b454a011c7
---

# [AssetSettingsProvider](AssetSettingsProvider.md).CreateProviderFromResourcePath

## Declaration

```csharp
public static AssetSettingsProvider CreateProviderFromResourcePath(string settingsWindowPath,
string resourcePath,
IEnumerable<string> keywords);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settingsWindowPath | Path of the settings in the Settings window. Uses "/" as separator. The last token becomes the settings label if none is provided. |
| resourcePath | Path of the resource on disk. |
| keywords | List of keywords to compare against what the user is searching for. When the user enters values in the search box on the Settings window, [SettingsProvider.HasSearchInterest](SettingsProvider.HasSearchInterest.md) tries to match those keywords to this list. |

### Returns

**AssetSettingsProvider**
Returns an AssetSettingsProvider that will create an [Editor](Editor.md) for this particular asset.

### Description

Create an [AssetSettingsProvider](AssetSettingsProvider.md) from an asset resource path.
