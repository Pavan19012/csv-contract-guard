
import { useState } from 'react'
import './UploadSection.css'

// Use the deployed backend URL in production.
// Fall back to localhost when running the frontend locally.
const API_BASE_URL =
  import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'

function UploadSection() {
  const [selectedFile, setSelectedFile] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [analysis, setAnalysis] = useState(null)
  const [error, setError] = useState('')

  // Handle CSV file selection
  function handleFileChange(event) {
    const file = event.target.files[0]

    if (!file) return

    if (!file.name.toLowerCase().endsWith('.csv')) {
      setError('Please select a valid CSV file.')
      setSelectedFile(null)
      setAnalysis(null)
      event.target.value = ''
      return
    }

    setSelectedFile(file)
    setAnalysis(null)
    setError('')
  }

  // Send CSV file to FastAPI
  async function handleAnalyze() {
    if (!selectedFile) return

    setIsLoading(true)
    setError('')
    setAnalysis(null)

    const formData = new FormData()
    formData.append('file', selectedFile)

    try {
      const response = await fetch(
        `${API_BASE_URL}/upload`,
        {
          method: 'POST',
          body: formData
        }
      )

      const result = await response.json()

      if (!response.ok || !result.success) {
        throw new Error(
          result.message || 'Unable to analyze CSV file.'
        )
      }

      const analysisResult = result.data?.analysis

      if (!analysisResult) {
        throw new Error('Analysis data was not returned by the server.')
      }

      setAnalysis(analysisResult)

    } catch (err) {
      setError(err.message || 'Something went wrong.')

    } finally {
      setIsLoading(false)
    }
  }

  // Reset the application
  function handleReset() {
    setSelectedFile(null)
    setAnalysis(null)
    setError('')

    const input = document.getElementById('csv-upload')

    if (input) {
      input.value = ''
    }
  }

  return (
    <div className="upload-container">

      {/* Hero section */}
      <div className="hero-section">
        <div className="hero-badge">
          DATA QUALITY ANALYSIS
        </div>

        <h1>
          Validate your data.
          <span> Trust your results.</span>
        </h1>

        <p>
          Upload your CSV file and instantly detect missing
          values, duplicates, invalid data types and schema issues.
        </p>
      </div>

      {/* Upload section */}
      <div className="upload-card">

        <div className="upload-icon">
          <span>↑</span>
        </div>

        <h2>Upload your CSV file</h2>

        <p className="upload-description">
          Select a CSV file from your computer to begin analysis.
        </p>

        <label htmlFor="csv-upload" className="file-label">
          Choose CSV File
        </label>

        <input
          id="csv-upload"
          type="file"
          accept=".csv,text/csv"
          onChange={handleFileChange}
          className="file-input"
        />

        {selectedFile && (
          <div className="selected-file">
            <span className="file-symbol">▤</span>

            <div className="file-details">
              <strong>{selectedFile.name}</strong>
              <small>
                {(selectedFile.size / 1024).toFixed(2)} KB
              </small>
            </div>

            <span className="file-check">✓</span>
          </div>
        )}

        <button
          className="analyze-button"
          onClick={handleAnalyze}
          disabled={!selectedFile || isLoading}
        >
          {isLoading ? 'Analyzing...' : 'Analyze CSV →'}
        </button>

        {isLoading && (
          <p className="loading-message">
            Processing your CSV file. Please wait...
          </p>
        )}

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

      </div>

      {/* Analysis report */}
      {analysis && (
        <div className="report-section">

          <div className="report-header">
            <div>
              <div className="hero-badge">
                ANALYSIS COMPLETE
              </div>

              <h2>Analysis Report</h2>

              <p>Results for {selectedFile.name}</p>
            </div>

            <span className={
              analysis.schema_validation?.is_valid
                ? 'valid-badge'
                : 'invalid-badge'
            }>
              {analysis.schema_validation?.is_valid
                ? '✓ Schema Valid'
                : '⚠ Schema Issues'}
            </span>
          </div>

          {/* File summary */}
          <h3 className="report-subheading">
            File Summary
          </h3>

          <div className="report-grid">
            <div className="report-card">
              <span>Total Records</span>
              <strong>
                {analysis.file_summary?.total_records ?? 0}
              </strong>
            </div>

            <div className="report-card">
              <span>Total Columns</span>
              <strong>
                {analysis.file_summary?.total_columns ?? 0}
              </strong>
            </div>
          </div>

          {/* Data quality */}
          <h3 className="report-subheading">
            Data Quality
          </h3>

          <div className="report-grid">
            <div className="report-card">
              <span>Missing Values</span>
              <strong>
                {analysis.data_quality?.total_missing_values ?? 0}
              </strong>
            </div>

            <div className="report-card">
              <span>Duplicate Records</span>
              <strong>
                {analysis.data_quality?.total_duplicates ?? 0}
              </strong>
            </div>

            <div className="report-card">
              <span>Blank Rows</span>
              <strong>
                {analysis.data_quality?.blank_rows ?? 0}
              </strong>
            </div>
          </div>

          {/* Missing values by column */}
          <h3 className="report-subheading">
            Missing Values by Column
          </h3>

          <div className="column-report">
            {Object.entries(
              analysis.data_quality?.missing_values ?? {}
            ).map(([column, count]) => (
              <div className="column-row" key={column}>
                <span>{column}</span>
                <strong>{count}</strong>
              </div>
            ))}
          </div>

          {/* Schema validation */}
          <h3 className="report-subheading">
            Schema Validation Details
          </h3>

          <div className="schema-details">

            <p>
              <strong>Missing Columns:</strong>{' '}
              {(
                analysis.schema_validation?.column_result?.missing_column ?? []
              ).join(', ') || 'None'}
            </p>

            <p>
              <strong>Unexpected Columns:</strong>{' '}
              {(
                analysis.schema_validation?.column_result?.unexpected_col ?? []
              ).join(', ') || 'None'}
            </p>

            <p>
              <strong>Missing Required Fields:</strong>{' '}
              {JSON.stringify(
                analysis.schema_validation?.required_field_validation?.missing_values ?? {}
              )}
            </p>

            <p>
              <strong>Invalid Data Types:</strong>{' '}
              {JSON.stringify(
                analysis.schema_validation?.type_data_validation?.invalid_values ?? {}
              )}
            </p>

          </div>

          {/* Email validation */}
          <h3 className="report-subheading">
            Email Validation Details
          </h3>

          {(() => {
            const invalidEmails =
              analysis.schema_validation
                ?.email_validation
                ?.invalid_emails
                ?.email ?? []

            return invalidEmails.length > 0 ? (
              <div className="schema-details">

                <p>
                  <strong>
                    {invalidEmails.length} invalid email(s) found.
                  </strong>
                </p>

                {invalidEmails.map((item, index) => (
                  <div className="column-row" key={`${item.row}-${index}`}>
                    <span>
                      CSV Row {item.row}: {item.value}
                    </span>

                    <strong>Invalid</strong>
                  </div>
                ))}

              </div>
            ) : (
              <div className="schema-details">
                <p>
                  <strong>✓ All provided email addresses have valid formats.</strong>
                </p>
              </div>
            )
          })()}

          <button
            className="reset-button"
            onClick={handleReset}
          >
            Analyze Another File
          </button>

        </div>
      )}

      {/* Features section */}
      <div className="features-section">

        <div className="feature">
          <span>01</span>
          <h3>Schema Validation</h3>
          <p>Identify missing and unexpected columns.</p>
        </div>

        <div className="feature">
          <span>02</span>
          <h3>Data Quality</h3>
          <p>Detect missing values and duplicate records.</p>
        </div>

        <div className="feature">
          <span>03</span>
          <h3>Type Checking</h3>
          <p>Identify invalid data types in your CSV.</p>
        </div>

      </div>

    </div>
  )
}

export default UploadSection
