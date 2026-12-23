---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RegisterCustomDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RegisterCustomDependency.html"
source_sha256: 1e550f94945d9bc0797af97bd45d48b522c347536a8cd3e4b3817e0bf5061c12
---

# [AssetDatabase](AssetDatabase.md).RegisterCustomDependency

## Declaration

```csharp
public static void RegisterCustomDependency(string dependency,
Hash128 hashOfValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dependency | Name of dependency. You can use any name you like, but because these names are global across all your Assets, it can be useful to use a naming convention (eg a path-based naming system) to avoid clashes with other custom dependency names. |
| hashOfValue | A Hash128 value of the dependency. |

### Description

Allows you to register a custom dependency that Assets can be dependent on. If you register a custom dependency, and specify that an Asset is dependent on it, then the Asset will get re-imported if the custom dependency changes.

If an asset has a dependency to a custom dependency and the hash value of the custom dependency is changed, then the asset will get reimported. You can change the hash by calling RegisterCustomDependency again, and passing the same name, and a new value for the hash.  
  
 The reimport happens when either AssetDatabase.Refresh is called or it imported using AssetDatabase.ImportAsset().  
  
 For an example for how to use custom dependencies goto [AssetImportContext.DependsOnCustomDependency](AssetImporters.AssetImportContext.DependsOnCustomDependency.md)  
  
 **Exception**  
You should not call RegisterCustomDependency from any code that is executed during the Asset import process. If you do, this method will throw an exception.
