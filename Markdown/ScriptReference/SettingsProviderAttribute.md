---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsProviderAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsProviderAttribute.html"
source_sha256: b52653383fa9cd999bf8b9759b22c3171fa683e15418199942304d0d14f2a5f1
---

# SettingsProviderAttribute

class in
UnityEditor

## Declaration

```csharp

```

### Description

Attribute used to register a new [SettingsProvider](SettingsProvider.md). Use this attribute to decorate a function that returns an instance of a [SettingsProvider](SettingsProvider.md). If the function returns null, no SettingsProvider appears in the Settings window.

```csharp
using System.IO;
using System.Linq;
using UnityEditor;

class MyCustomSettingsProvider : SettingsProvider
{
    const string k_MyCustomSettingsPath = "Resources/MyCustomSettings.asset";
    public MyCustomSettingsProvider(string path, SettingsScope scope)
        : base(path, scope) {}

    public static bool IsSettingsAvailable()
    {
        return File.Exists(k_MyCustomSettingsPath);
    }

    [SettingsProvider]
    public static SettingsProvider CreateMyCustomSettingsProvider()
    {
        if (IsSettingsAvailable())
        {
            return new MyCustomSettingsProvider("MyCustomSettings", SettingsScope.Project);
        }

        // Settings Asset doesn't exist yet. No need to display anything in the Settings window.
        return null;
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [SettingsProviderAttribute](SettingsProviderAttribute-ctor.md) | Creates a new SettingsProviderAttribute used to register new SettingsProvider. |
