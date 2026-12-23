---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.CustomObjectIndexerAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.CustomObjectIndexerAttribute.html"
source_sha256: e09fc28644d1be89e73714ec0bf930f72376a58fafb836f337b7ab8eb170b116
---

# CustomObjectIndexerAttribute

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Allows a user to register a custom Indexing function for a specific type.

When you have special properties you would like to index for an asset or a Unity Object, Unity suggests Writing a custom indexer routine . The newly indexed words or properties will allow the user to search for them using the [Search Query Language](Search.QueryEngine.md). The registered function must be of type: `static void MyCustomIndexer(CustomObjectIndexerTarget context, ObjectIndexer indexer);`  
  
 See [ObjectIndexer](Search.ObjectIndexer.md) for the various methods you can invoke on `indexer`.  
  
 The [CustomObjectIndexerTarget](Search.CustomObjectIndexerTarget.md) `context` argument can be used to access additional information about what is about to be indexed.

```csharp
[CustomObjectIndexer(typeof(Material))]
internal static void MaterialShaderReferences(CustomObjectIndexerTarget context, ObjectIndexer indexer)
{
   var material = context.target as Material;
   if (material == null)
       return;

   if (material.shader)
   {
       var fullShaderName = material.shader.name.ToLowerInvariant();
       var shortShaderName = System.IO.Path.GetFileNameWithoutExtension(fullShaderName);
       indexer.AddProperty("ref", shortShaderName, context.documentIndex);
       indexer.AddProperty("ref", fullShaderName, context.documentIndex);
   }
}
```

### Properties

| Property | Description |
| --- | --- |
| [type](Search.CustomObjectIndexerAttribute-type.md) | Each time an object of a specific type is indexed, the registered function is called. |
| [version](Search.CustomObjectIndexerAttribute-version.md) | Version of the custom indexer. Increment this number to have the indexer re-index the indexes. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CustomObjectIndexerAttribute](Search.CustomObjectIndexerAttribute-ctor.md) | Register a new Indexing function bound to the specific type. |
