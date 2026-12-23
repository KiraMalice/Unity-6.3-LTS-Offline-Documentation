---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsProviderGroupAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsProviderGroupAttribute.html"
source_sha256: e04eab5c035dc633e89c8be15d35d13faf7a053dff3f6204f990eb738a0db729
---

# SettingsProviderGroupAttribute

class in
UnityEditor

## Declaration

```csharp

```

### Description

Attribute used to register multiple [SettingsProvider](SettingsProvider.md) items. Use this attribute to decorate a function that returns an array of [SettingsProvider](SettingsProvider.md) instances. If the function returns null, no SettingsProvider appears in the Settings window.

```csharp
using System.IO;
using System.Linq;
using UnityEditor;

class XRSettings : SettingsProvider
{
    const string k_XRSettingsFolder = "Assets/Editor/XRSettings";
    public XRSettings(string path, SettingsScope scope = SettingsScope.Project)
        : base(path, scope)
    {
    }

    [SettingsProviderGroup]
    public static SettingsProvider[] CreateProviders()
    {
        var files = Directory.GetFileSystemEntries(k_XRSettingsFolder, "*.json");
        return files.Select(entry =>
        {
            // First parameter is the path of the settings in the Settings window.
            return new XRSettings("Project/XRSettings/" + Path.GetFileNameWithoutExtension(entry));
        }).ToArray();
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [SettingsProviderGroupAttribute](SettingsProviderGroupAttribute-ctor.md) | Creates a SettingsProviderGroupAttribute used to register multiple SettingsProviders. |
