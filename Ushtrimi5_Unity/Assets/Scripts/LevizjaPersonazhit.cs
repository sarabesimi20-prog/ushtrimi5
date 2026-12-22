
using UnityEngine;

public class LevizjaPersonazhit : MonoBehaviour
{
    [SerializeField] private float shpejtesia = 3f;

    private SpriteRenderer spriteRenderer;
    private Animator animator;

    private void Awake()
    {
        spriteRenderer = GetComponent<SpriteRenderer>();
        animator = GetComponent<Animator>();
    }

    private void Update()
    {
        float drejtimi = Input.GetAxisRaw("Horizontal");

        transform.Translate(
            Vector3.right * drejtimi * shpejtesia * Time.deltaTime
        );

        if (drejtimi < 0)
            spriteRenderer.flipX = true;
        else if (drejtimi > 0)
            spriteRenderer.flipX = false;

        if (animator != null)
            animator.SetFloat("Speed", Mathf.Abs(drejtimi));
    }
}
