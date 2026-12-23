---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.IsPersistableType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.IsPersistableType.html"
source_sha256: 0845d4a5329ce52302fa7e71ef154338560fc430e228091284e5f379a3b20f15
---

# [PropertyDatabase](Search.PropertyDatabase.md).IsPersistableType

## Declaration

```csharp
public static bool IsPersistableType(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | A type. |

### Returns

**bool**
True if the type can be persisted in the file, false otherwise.

### Description

Returns a boolean indicating if a type can be persisted into the backing file.

Only certain types can be persisted in the backing file to survive a domain reload and quitting Unity. However, any type can be stored without backing in the [PropertyDatabase](Search.PropertyDatabase.md). You can always decompose your custom objects into smaller properties that can be persisted if you absolutely need persistence.

```csharp
// Any object can be stored in the property database, but only
// some of them will be persisted in the database file. All others
// will disappear after the current Unity session. If you absolutely need your
// data to be persisted, you can decompose your it into smaller properties that can
// be serialized.
var customTypeValue = new MyCustomType(42, "myValue");
if (PropertyDatabase.IsPersistableType(typeof(MyCustomType)))
{
    stored = propertyDatabase.Store("path/to/my/asset", "m_customTypeValue", customTypeValue);
    if (!stored)
        Debug.LogWarning("Property m_customTypeValue did not store.");
}
else
{
    stored = propertyDatabase.Store("path/to/my/asset", "m_customTypeValue.value", customTypeValue.value);
    if (!stored)
        Debug.LogWarning("Property m_customTypeValue.value did not store.");
    stored = propertyDatabase.Store("path/to/my/asset", "m_customTypeValue.name", customTypeValue.name);
    if (!stored)
        Debug.LogWarning("Property m_customTypeValue.name did not store.");
}
```

Additional resources: [PropertyDatabaseType](Search.PropertyDatabaseType.md).
