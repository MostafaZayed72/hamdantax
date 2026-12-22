export default defineEventHandler(async (event) => {
  const body = await readBody(event)

  const name = String(body?.name || '').trim()
  const email = String(body?.email || '').trim()
  const phone = String(body?.phone || '').trim()
  const service = String(body?.service || 'General Inquiry').trim()
  const message = String(body?.message || '').trim()
  const smsConsent = Boolean(body?.smsConsent)
  const attribution = String(body?.attribution || '').trim()

  if (!name || !email || !message) {
    throw createError({
      statusCode: 400,
      statusMessage: 'Name, email, and message are required.'
    })
  }

  const config = useRuntimeConfig(event)
  const resendApiKey =
    (config.resendApiKey as string) ||
    process.env.RESEND_API_KEY ||
    ''

  if (!resendApiKey) {
    throw createError({
      statusCode: 500,
      statusMessage: 'Email service is not configured on the server.'
    })
  }

  const escapeHtml = (str: string) =>
    str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')

  const html = `
    <div style="font-family: Arial, sans-serif; max-width: 640px; margin: 0 auto; color: #0f172a; border: 1px solid #e2e8f0; border-radius: 12px; overflow: hidden;">
      <div style="background: #0f172a; color: #ffffff; padding: 20px 24px;">
        <div style="font-size: 12px; text-transform: uppercase; letter-spacing: 1px; color: #7dd3fc; font-weight: bold;">New Website Inquiry — hamdantax.com</div>
        <h2 style="margin: 6px 0 0 0; font-size: 20px;">${escapeHtml(service)}</h2>
      </div>
      <div style="padding: 24px; background: #ffffff;">
        <table style="width: 100%; border-collapse: collapse; font-size: 14px;">
          <tr><td style="padding: 8px 0; color: #64748b; width: 140px;"><strong>Name:</strong></td><td style="padding: 8px 0;">${escapeHtml(name)}</td></tr>
          <tr><td style="padding: 8px 0; color: #64748b;"><strong>Email:</strong></td><td style="padding: 8px 0;"><a href="mailto:${escapeHtml(email)}">${escapeHtml(email)}</a></td></tr>
          <tr><td style="padding: 8px 0; color: #64748b;"><strong>Phone:</strong></td><td style="padding: 8px 0;">${escapeHtml(phone || 'Not provided')}</td></tr>
          <tr><td style="padding: 8px 0; color: #64748b;"><strong>Service:</strong></td><td style="padding: 8px 0;">${escapeHtml(service)}</td></tr>
          <tr><td style="padding: 8px 0; color: #64748b;"><strong>SMS Consent:</strong></td><td style="padding: 8px 0;">${smsConsent ? 'Opted In' : 'Not Opted In'}</td></tr>
        </table>
        <div style="margin-top: 16px; padding: 14px; background: #f8fafc; border-left: 4px solid #0284c7; border-radius: 4px;">
          <div style="font-size: 12px; font-weight: bold; color: #475569; margin-bottom: 6px;">MESSAGE</div>
          <div style="white-space: pre-wrap; font-size: 14px; line-height: 1.5;">${escapeHtml(message)}</div>
        </div>
        ${
          attribution
            ? `<div style="margin-top: 16px; padding: 10px 14px; background: #f0f9ff; border-radius: 6px; font-size: 12px; color: #0369a1;"><strong>Lead Attribution:</strong> ${escapeHtml(attribution)}</div>`
            : ''
        }
      </div>
    </div>
  `

  const res = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${resendApiKey}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      from: "Beacon CPAs Website <info@beaconcpa.net>",
      to: ['beaconcpas@gmail.com'],
      reply_to: email,
      subject: `New Contact Inquiry: ${name} — ${service}`,
      html
    })
  })

  if (!res.ok) {
    const errText = await res.text()
    console.error('Resend API error:', res.status, errText)
    throw createError({
      statusCode: 502,
      statusMessage: 'Failed to send inquiry email. Please call 833-255-8291.'
    })
  }

  return { ok: true }
})
