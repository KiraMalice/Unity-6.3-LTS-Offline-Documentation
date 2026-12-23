---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.html"
source_sha256: 89f630edab3cdde6df296ea659787d62214efaf0e29c3cda29149cab1b907082
---

# StringView

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Structure that holds a view on a string, with a specified range of [startIndex, endIndex[.

A [StringView](Search.StringView.md) contains only a reference to the original string, a start and an end index. It can be used to quickly create substrings or do any other operations that would return a contiguous subset of the original string, without actually copying the data.

### Static Properties

| Property | Description |
| --- | --- |
| [empty](Search.StringView-empty.md) | An empty StringView. |
| [nil](Search.StringView-nil.md) | A null StringView. |

### Properties

| Property | Description |
| --- | --- |
| [baseString](Search.StringView-baseString.md) | The base string which this StringView references. |
| [endIndex](Search.StringView-endIndex.md) | The end index. |
| [length](Search.StringView-length.md) | The length of this StringView. |
| [startIndex](Search.StringView-startIndex.md) | The start index. |
| [this[int]](Search.StringView.Index_operator.md) | Gets the character at a specified position in the current StringView. |
| [valid](Search.StringView-valid.md) | Boolean indicating if the StringView is valid. |

### Constructors

| Constructor | Description |
| --- | --- |
| [StringView](Search.StringView-ctor.md) | Constructs a StringView over an entire string. |

### Public Methods

| Method | Description |
| --- | --- |
| [Contains](Search.StringView.Contains.md) | Checks if a character is contained in the StringView. |
| [EndsWith](Search.StringView.EndsWith.md) | Checks if the StringView ends with the character c. |
| [Equals](Search.StringView.Equals.md) | Checks if the StringView is equal to the object. |
| [GetEnumerator](Search.StringView.GetEnumerator.md) | Gets a character enumerator over this StringView. |
| [GetHashCode](Search.StringView.GetHashCode.md) | Gets the hashcode of this StringView. |
| [IndexOf](Search.StringView.IndexOf.md) | Returns the index of the first occurence of another StringView within this one. |
| [LastIndexOf](Search.StringView.LastIndexOf.md) | Returns the index of the last occurence of another StringView within this one. |
| [StartsWith](Search.StringView.StartsWith.md) | Checks if the StringView starts with the character c. |
| [Substring](Search.StringView.Substring.md) | Returns a substring of the current StringView, starting at index start and until the end of the StringView. |
| [ToString](Search.StringView.ToString.md) | Converts the current StringView into a string. |
| [Trim](Search.StringView.Trim.md) | Returns a new StringView in which all leading and trailing occurrences of a set of specified characters from the current StringView are removed. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Search.StringView-operator_stringView.md) | Implicit boolean conversion operator. |
| [operator !=](Search.StringView-operator_ne.md) | The not equals operator. |
| [operator ==](Search.StringView-operator_eq.md) | The equals operator. |
