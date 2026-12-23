---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializedProperty-numericType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializedProperty-numericType.html"
source_sha256: 57a67a57530da48f40fa5c4fb48e1384f21fe549f36fd9169a272ea6459218aa
---

# [SerializedProperty](SerializedProperty.md).numericType

## Declaration

```csharp
public SerializedPropertyNumericType numericType;
```

### Description

Return the precise type for Integer and Floating point properties. (Read Only)

The [propertyType](SerializedProperty-propertyType.md) property classifies all supported Integer types as [SerializedPropertyType.Integer](SerializedPropertyType.Integer.md), and both single and double precision Float types as [SerializedPropertyType.Float](SerializedPropertyType.Float.md).
This property exposes the precise type, for example [SerializedPropertyNumericType.UInt8](SerializedPropertyNumericType.UInt8.md) and [SerializedPropertyNumericType.Double](SerializedPropertyNumericType.Double.md), and is more efficient than using the string-based [type](SerializedProperty-type.md) property.
For enum properties ([SerializedPropertyType.Enum](SerializedPropertyType.Enum.md)) it returns the underlying type.
For non-numeric types it returns [SerializedPropertyNumericType.Unknown](SerializedPropertyNumericType.Unknown.md).

```csharp
using System;
using System.Text;
using UnityEditor;
using UnityEngine;

public class NumericTypeExample : ScriptableObject
{
    public byte m_byte;
    public int m_int;
    public long m_long;
    public float m_float;
    public double m_double;

    [Flags]
    public enum UIntFlags : uint
    {
        None = 0,
        Flag31 = 1 << 30,
        Flag32 = 1u << 31,
    }
    public UIntFlags m_uintFlags;
    public string m_string;

    [MenuItem("Example/SerializedProperty NumericType API")]
    static void TestMethod()
    {
        // This example demonstrates how numericType exposes more precise details of the type
        NumericTypeExample obj = ScriptableObject.CreateInstance<NumericTypeExample>();
        SerializedObject serializedObject = new SerializedObject(obj);

        var serializedProperty = serializedObject.FindProperty("m_byte");
        var sb = new StringBuilder();
        do
        {
            sb.AppendLine(String.Format("Name: {0,-11} propertyType: {1,-7} numericType: {2}",
                serializedProperty.name, serializedProperty.propertyType, serializedProperty.numericType));
        }
        while (serializedProperty.Next(false));

        //Expected output:
        //Name: m_byte      propertyType: Integer numericType: UInt8
        //Name: m_int       propertyType: Integer numericType: Int32
        //Name: m_long      propertyType: Integer numericType: Int64
        //Name: m_float     propertyType: Float   numericType: Float
        //Name: m_double    propertyType: Float   numericType: Double
        //Name: m_uintFlags propertyType: Enum    numericType: UInt32
        //Name: m_string    propertyType: String  numericType: Unknown
        Debug.Log(sb.ToString());
    }
}
```
