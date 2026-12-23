---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ObjectIndexer.IndexProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ObjectIndexer.IndexProperty.html"
source_sha256: bb1d818065f1e94b065ef00a752b03babb7249f447be7cc805c7104ba35b4f55
---

# [ObjectIndexer](Search.ObjectIndexer.md).IndexProperty

## Declaration

```csharp
public void IndexProperty(int documentIndex,
string name,
string value,
bool saveKeyword);
```

## Declaration

```csharp
public void IndexProperty(int documentIndex,
string propertyName,
string value);
```

## Declaration

```csharp
public void IndexProperty(int documentIndex,
string propertyName,
string value,
bool saveKeyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentIndex | Document where the indexed word was found. |
| name | Key used to retrieve the value. |
| value | Value to add to the index. |
| saveKeyword | Define if we store this key in the keyword registry of the index. |
| propertyName | Name of the property to use as the key to the index entry. |

### Description

Adds a property value to the index. A property is specified with a key and a string value.

The following example indexes a new boolean property named `testismobilefriendly` that will be used to search textures that match `testismobilefriendly=true` or `testismobilefriendly=false`.

```csharp
[CustomObjectIndexer(typeof(Texture2D))]
static void IndexMobileFriendlyTexture(CustomObjectIndexerTarget target, ObjectIndexer indexer)
{
    var texture = target.target as Texture2D;
    if (texture == null)
        return;

    bool isMobileFriendly = texture.width < 64 && texture.height < 64;

    // Important Notes:
    // Use IndexProperty<PropertyType, PropertyTypeOwner> to ensure testismobilefriendly is available in the QueryBuilder.
    // Prefix propertyname with something (ex: PropertyOwnerType) to have a unique property name that won't clash in the QueryBuilder
    // saveKeyword: false -> Ensure the index keyword list won't be polluted with the keyword VALUES.
    indexer.IndexProperty<bool, Texture2D>(target.documentIndex, "Texture2D.testismobilefriendly", isMobileFriendly.ToString(), saveKeyword: false);
}
```

See [SearchIndexer.AddProperty](Search.SearchIndexer.AddProperty.md) for more information and examples about indexing properties.

---

## Declaration

```csharp
Obsolete 


public void IndexProperty(int documentIndex,
string name,
string value,
bool saveKeyword,
bool exact);
```

## Declaration

```csharp
Obsolete 


public void IndexProperty(int documentIndex,
string name,
string value,
bool saveKeyword,
bool exact);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentIndex | Document where the indexed word was found. |
| name | Key used to retrieve the value. |
| value | Value to add to the index. |
| saveKeyword | Define whether to store this key in the keyword registry of the index. |
| exact | If exact is true, store only the exact match of the value (not variations) in the index. |

### Description

Adds a property value to the index. A property is specified with a key and a string value.
