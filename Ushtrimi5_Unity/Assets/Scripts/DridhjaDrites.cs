
using UnityEngine;

[RequireComponent(typeof(Light))]
public class DridhjaDrites : MonoBehaviour
{
    [SerializeField] private float intensitetiMin = 0.8f;
    [SerializeField] private float intensitetiMax = 2.5f;
    [SerializeField] private float shpejtesia = 1.5f;

    private Light drita;

    private void Awake()
    {
        drita = GetComponent<Light>();
    }

    private void Update()
    {
        float zhurma = Mathf.PerlinNoise(Time.time * shpejtesia, 0f);

        drita.intensity = Mathf.Lerp(
            intensitetiMin,
            intensitetiMax,
            zhurma
        );
    }
}
