---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryListBlockAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryListBlockAttribute.html"
source_sha256: 97318e2564426caa55bda62e16a6f824ccc6e7532581067988a4ab66f998d942
---

# QueryListBlockAttribute

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

This attribute can be used on a class deriving from [QueryListBlock](Search.QueryListBlock.md) to display in query builder mode a special block that will propose a fixed set of values when clicked.

The following example shows how to display a custom list block for the `shader` filter block.

```csharp
[QueryListBlock("Decal", "Shader", "shader")]
class ShaderDecalBlockList : QueryListBlock
{
    public ShaderDecalBlockList(IQuerySource source, string id, string value, QueryListBlockAttribute attr)
        : base(source, id, value, attr)
    {
    }

    public override IEnumerable<SearchProposition> GetPropositions(SearchPropositionFlags flags = SearchPropositionFlags.None)
    {
        var shaderIcon = EditorGUIUtility.Load("Shader Icon") as Texture2D;
        yield return new SearchProposition(category: null, "HDRP Decal", "Decal", icon: shaderIcon);
        yield return new SearchProposition(category: null, "URP Decal", "DecalURP", icon: shaderIcon);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [category](Search.QueryListBlockAttribute-category.md) | Category. |
| [id](Search.QueryListBlockAttribute-id.md) | Filter id of the block. |
| [ids](Search.QueryListBlockAttribute-ids.md) | A set of IDs for which the list block will be displayed. |
| [name](Search.QueryListBlockAttribute-name.md) | Displayed name of the block. |
| [op](Search.QueryListBlockAttribute-op.md) | Default operator assigned to the filter when the value changes. |
| [type](Search.QueryListBlockAttribute-type.md) | The list block type is used to get the the icon to be displayed instead of the block name. |

### Constructors

| Constructor | Description |
| --- | --- |
| [QueryListBlockAttribute](Search.QueryListBlockAttribute-ctor.md) | Register a list block for a given filter. |
