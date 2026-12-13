import { useRef, useState } from 'react'

const MAX_FILE_SIZE = 5 * 1024 * 1024

function ResumeUploader({ file, onFileChange }) {
  const inputRef = useRef(null)
  const [isDragging, setIsDragging] = useState(false)
  const [error, setError] = useState('')

  function validateAndSelect(selectedFile) {
    if (!selectedFile) return
    const isPdf = selectedFile.type === 'application/pdf' || selectedFile.name.toLowerCase().endsWith('.pdf')
    if (!isPdf) {
      setError('Please choose a PDF file.')
      return
    }
    if (selectedFile.size > MAX_FILE_SIZE) {
      setError('That file is larger than 5MB.')
      return
    }
    setError('')
    onFileChange(selectedFile)
  }

  function handleDrop(event) {
    event.preventDefault()
    setIsDragging(false)
    validateAndSelect(event.dataTransfer.files[0])
  }

  function removeFile() {
    onFileChange(null)
    if (inputRef.current) inputRef.current.value = ''
  }

  return <div className="field-group"><div className="field-label-row"><label htmlFor="resume-file">Resume PDF</label><span>Required</span></div>{file ? <div className="selected-file"><div className="pdf-icon">PDF</div><div className="selected-file-info"><strong>{file.name}</strong><span>{(file.size / 1024 / 1024).toFixed(2)} MB · Ready to analyze</span></div><button type="button" className="file-action" onClick={removeFile}>Remove</button><button type="button" className="replace-action" onClick={() => inputRef.current?.click()}>Replace</button></div> : <button type="button" className={`upload-zone ${isDragging ? 'is-dragging' : ''}`} onClick={() => inputRef.current?.click()} onDragOver={(event) => { event.preventDefault(); setIsDragging(true) }} onDragLeave={() => setIsDragging(false)} onDrop={handleDrop}><span className="upload-icon">↑</span><strong>Upload your resume</strong><span>Drag and drop your PDF here, or <u>browse files</u></span><small>PDF only · Max 5MB</small></button>}<input ref={inputRef} id="resume-file" type="file" accept="application/pdf,.pdf" hidden onChange={(event) => validateAndSelect(event.target.files[0])} />{error && <p className="input-error" role="alert">{error}</p>}</div>
}

export default ResumeUploader