---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderData.ConstantInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderData.ConstantInfo.html"
source_sha256: 28265a186989346b053a57ed6893b6a8425a76bb873a0882e3dbcbdd1daa0517
---

# ConstantInfo

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Provides information about a shader constant (uniform) value.

### Properties

| Property | Description |
| --- | --- |
| [ArraySize](ShaderData.ConstantInfo.ArraySize.md) | The number of elements in this constant (Read Only). If this value is greater than 1, the constant is an array. |
| [Columns](ShaderData.ConstantInfo.Columns.md) | If the constant is a matrix or vector type, this stores the number of columns. Otherwise, the value is 0. (Read Only) |
| [ConstantType](ShaderData.ConstantInfo.ConstantType.md) | This constant's type (Read Only). |
| [DataType](ShaderData.ConstantInfo.DataType.md) | The element data type of this constant (Read Only). |
| [Index](ShaderData.ConstantInfo.Index.md) | The index of this constant in its buffer (Read Only). Typically, this is the byte offset from the start of the cbuffer, but depending on the platform, it may indicate another type of index. |
| [Name](ShaderData.ConstantInfo.Name.md) | The name of this constant (Read Only). |
| [Rows](ShaderData.ConstantInfo.Rows.md) | If the constant is a matrix type, this stores the number of rows. If the constant is a vector type, this value will be 1. Otherwise, the value is 0. (Read Only) |
| [StructFields](ShaderData.ConstantInfo.StructFields.md) | If the constant is a struct, this stores the fields of that struct. Otherwise, the value is null. (Read Only) |
| [StructSize](ShaderData.ConstantInfo.StructSize.md) | If the constant is a struct, this stores the size (in bytes) of the struct. Otherwise, the value is 0. (Read Only) |
