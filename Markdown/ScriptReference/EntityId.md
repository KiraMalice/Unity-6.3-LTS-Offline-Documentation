---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId.html"
source_sha256: a066028c13e35e04a27c25cb899fb51a60c77be1829de4dbea3384a6f8e29747
---

# EntityId

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A unique identifier for a Unity object.

Unity assigns an `EntityId` to every object it loads or creates, and uses that identifier to refer to the object for as long as the object exists. To get the identifier of an object, use `Object.GetEntityId`. To resolve an identifier back to an object, use [Resources.EntityIdToObject](Resources.EntityIdToObject.md).  
  
The internal representation of `EntityId` is an implementation detail and might change between versions. To ensure compatibility, avoid the following patterns:

- Assuming any particular bit layout or sign conventions.
- Manipulating individual bits of the `EntityId` value.
- Sorting `EntityId` values to determine creation order.
- Using `Object.GetHashCode` as a substitute for, or to derive, an `EntityId`.
- Serializing `EntityId` with `ToString` and deserializing with integer parsing.

To work with `EntityId` values, use the provided API methods, such as [EntityId.IsValid](EntityId.IsValid.md), [EntityId.Equals](EntityId.Equals.md), and [EntityId.GetHashCode](EntityId.GetHashCode.md).  
  
`EntityId` converts implicitly to and from `int`, so existing code that contains object identifiers in integers continues to compile. Store object identity in `EntityId` fields, parameters, and collection keys rather than in `int` values, and use the `EntityId` API instead of integer arithmetic.  
  
**Note**: Code that previously used `InstanceID` as an integer should be updated to use the `EntityId` API methods instead.  
  
Additional resources: [Migrate from InstanceID to EntityId](../Manual/instanceid-to-entityid-migration.md).

### Static Properties

| Property | Description |
| --- | --- |
| [None](EntityId.None.md) | Gets an EntityId that represents no valid Object or Entity. Use this to indicate an invalid or unassigned identifier. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](EntityId.CompareTo.md) | Compares this EntityId to another EntityId. |
| [Equals](EntityId.Equals.md) | Determines whether the specified object is equal to this EntityId. |
| [GetHashCode](EntityId.GetHashCode.md) | Returns a hash code for this EntityId. |
| [IsValid](EntityId.IsValid.md) | Determines whether this EntityId is set to a value other than None. |
| [ToString](EntityId.ToString.md) | Returns a string representation of this EntityId. |

### Operators

| Operator | Description |
| --- | --- |
| [EntityId](EntityId-operator_int.md) | Implicitly converts an integer to an EntityId. |
| [int](EntityId-operator_EntityId.md) | Implicitly converts an EntityId to an integer. |
| [operator !=](EntityId-operator_ne.md) | Determines whether two EntityId instances are not equal. |
| [operator <](EntityId-operator_lt.md) | Determines whether the first EntityId is less than the second. |
| [operator ==](EntityId-operator_eq.md) | Determines whether two EntityId instances are equal. |
| [operator >](EntityId-operator_gt.md) | Determines whether the first EntityId is greater than the second. |
| [Unknown operator](EntityId-operator_.md) | Determines whether the first EntityId is less than or equal to the second. |
| [Unknown operator](EntityId-operator_.md) | Determines whether the first EntityId is greater than or equal to the second. |
