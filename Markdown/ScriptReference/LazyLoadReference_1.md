---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LazyLoadReference_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LazyLoadReference_1.html"
source_sha256: 8967033c47b56db3466eb3f9bcb1e6b03905f99d70b85ebd4868f0c7f30f811c
---

# LazyLoadReference<T0>

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Serializable lazy reference to a UnityEngine.Object contained in an asset file.

Allows an asset to reference another asset but delays loading the referenced asset until it is used, instead of loading it when the referencing object is deserialized.  
  
**Typical use cases**:  
- For importer settings that need to reference assets but reading the settings from disk cannot load the referenced assets because they may not be imported and are not yet accessible.  
- For reducing the time it takes to open a scene by loading only the assets needed for the initial set up, or display, in Edit Mode.  
  
**Notes:**

- A lazy reference has a slight performance overhead compared to a direct reference.
- In a standalone player, all assets are loaded when the player is loaded, or when asset bundles are loaded.

```csharp
using UnityEditor.AssetImporters;
using UnityEngine;

[ScriptedImporter(1, "foo")]
public class FooImporter : ScriptedImporter
{
    public LazyLoadReference<Material> m_DefaultMaterial;

    public override void OnImportAsset(AssetImportContext ctx)
    {
        // At this point, 'm_DefaultMaterial' may refer to a material that has yet to be loaded into memory

        Material mat;
        if (!m_DefaultMaterial.isSet) // 'isSet' Does not load the referenced material even if not in memory.
        {
            mat = new Material(Shader.Find("Transparent/Diffuse"));
            ctx.AddObjectToAsset("mat", mat);
        }
        else
        {
            mat = m_DefaultMaterial.asset; // Will load referenced material if it is not already in memory.
        }

        var obj = GameObject.CreatePrimitive(PrimitiveType.Cube);
        obj.transform.GetComponent<MeshRenderer>().material = mat;

        ctx.AddObjectToAsset("main", obj);
        ctx.SetMainObject(obj);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [asset](LazyLoadReference_1-asset.md) | Accessor to the referenced asset. |
| [entityId](LazyLoadReference_1-entityId.md) | Returns the EntityId to the referenced asset. |
| [isBroken](LazyLoadReference_1-isBroken.md) | Convenience property that checks whether the reference is broken: refers to an object that is either not available or not loadable. |
| [isSet](LazyLoadReference_1-isSet.md) | Determines if an asset is being targeted, regardless of whether the asset is available for loading. |

### Constructors

| Constructor | Description |
| --- | --- |
| [LazyLoadReference\_1](LazyLoadReference_1-ctor.md) | Construct a new LazyLoadReference. |

### Operators

| Operator | Description |
| --- | --- |
| [LazyLoadReference<T>](LazyLoadReference_1-operator_T.md) | Implicit conversion from asset reference to LazyLoadReference. |
| [LazyLoadReference<T>](LazyLoadReference_1-operator_EntityId.md) | Implicit conversion from EntityId to LazyLoadReference. |
