---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyName.html"
source_sha256: 6a843a33bad377c54508b78f9e32f40f58d33f98b352decfed795339997a3e20
---

# PropertyName

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a string as an int for efficient lookup and comparison. Use this for common PropertyNames.  
  
Internally stores just an int to represent the string. A PropertyName can be created from a string but can not be converted back to a string. The same string always results in the same int representing that string. Thus this is a very efficient string representation in both memory and speed when all you need is comparison.  
  
PropertyName is serializable.  
  
ToString() is only implemented for debugging purposes in the editor it returns "theName:3737" in the player it returns "Unknown:3737".

### Constructors

| Constructor | Description |
| --- | --- |
| [PropertyName](PropertyName-ctor.md) | Initializes the PropertyName using a string. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](PropertyName.Equals.md) | Determines whether this instance and a specified object, which must also be a PropertyName object, have the same value. |
| [GetHashCode](PropertyName.GetHashCode.md) | Returns the underlying int as a hash code for this PropertyName. Use GetHashCode to use PropertyName as keys in hash tables. |
| [ToString](PropertyName.ToString.md) | For debugging purposes only. Returns the string value representing the string in the Editor. Returns "UnityEngine.PropertyName" in the player. |

### Static Methods

| Method | Description |
| --- | --- |
| [IsNullOrEmpty](PropertyName.IsNullOrEmpty.md) | Indicates whether the specified PropertyName is an Empty string. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](PropertyName-operator_ne.md) | Determines whether two specified PropertyName have a different string value. |
| [operator ==](PropertyName-operator_eq.md) | Determines whether two specified PropertyName have the same string value. Because two PropertyNames initialized with the same string value always have the same name index, we can simply perform a comparison of two ints to find out if the string value equals. |
| [PropertyName](PropertyName-operator_string.md) | Converts the string passed into a PropertyName. Additional resources: PropertyName.ctor(System.String). |
