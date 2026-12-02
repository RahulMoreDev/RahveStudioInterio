import { useState } from 'react'
const initial={name:'',email:'',phone:'',message:''}
export default function EnquiryForm(){
 const [values,setValues]=useState(initial),[errors,setErrors]=useState({}),[sent,setSent]=useState(false)
 const update=e=>{setValues({...values,[e.target.name]:e.target.value});setErrors({...errors,[e.target.name]:''})}
 const submit=e=>{
  e.preventDefault();const next={}
  if(!values.name.trim())next.name='Please enter your name.'
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(values.email))next.email='Please enter a valid email.'
  if(!/^[+\d][\d\s-]{7,15}$/.test(values.phone))next.phone='Please enter a valid phone number.'
  if(!values.message.trim())next.message='Please tell us about your project.'
  setErrors(next);if(!Object.keys(next).length)setSent(true)
 }
 return <section id="enquiry" className="enquiry">
  <div className="enquiry-heading"><h2><span/>ENQUIRE NOW<span/></h2></div>
  {sent?<div className="form-success" role="status"><h3>Thank you, {values.name}.</h3><p>Validation passed. This website is not connected to a sending service, so no enquiry was transmitted.</p><button type="button" onClick={()=>{setSent(false);setValues(initial)}}>Send another enquiry</button></div>:<form onSubmit={submit} noValidate>
   <label><span>MESSAGE</span><textarea name="message" value={values.message} onChange={update} rows="3" aria-invalid={!!errors.message}/></label>
   <div className="field-row">
    <label><span>NAME</span><input name="name" value={values.name} onChange={update} aria-invalid={!!errors.name}/></label>
    <label><span>EMAIL</span><input name="email" type="email" value={values.email} onChange={update} aria-invalid={!!errors.email}/></label>
   </div>
   <label><span>PHONE</span><input name="phone" type="tel" value={values.phone} onChange={update} aria-invalid={!!errors.phone}/></label>
   <div className="form-errors" aria-live="polite">{Object.values(errors).filter(Boolean).map(error=><p key={error}>{error}</p>)}</div>
   <button className="submit-button" type="submit">SUBMIT</button>
  </form>}
 </section>
}
