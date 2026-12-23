---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.RegistryInfo-isDefault.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.RegistryInfo-isDefault.html"
source_sha256: b25c385cb8442e80dc22fba98af9f6586d85481c287fdec1b005804b0841d7c7
---

# [RegistryInfo](PackageManager.RegistryInfo.md).isDefault

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public bool isDefault;
```

### Description

Whether this is the default, Unity registry or one of the scoped registries configured in the project manifest.

The default registry hosts the standard Unity packages. The Package Manager always looks for packages in the default registry unless a project manifest contains one or more scoped registries. When a manifest declares a scoped registry, the Package Manager uses the scope to determine whether to look for a package in that registry. You can configure scoped registries inside a `scopedRegistries` element of your Project manifest file. All configured registries must support the npm protocol.

```csharp
{
    "scopedRegistries": [
        {
            "name": "General",
            "url": "https://example.com/registry",
            "scopes": [ "com.example", "com.example.tools.physics"]
        }
    ],
    "dependencies": {
        "com.unity.animation": "1.0.0",
        "com.example.mycompany.tools.animation": "1.0.0",
        "com.example.animation": "1.0.0"
    }
}
```
