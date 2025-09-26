

# School Backend

This is the backend for a school management system. It provides APIs for managing users, and other school-related data.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

* Python 3.12
* pip
* virtualenv

### Installation

1. Clone the repository:
   ```sh
   git clone https://github.com/your-username/school-backend.git
   ```
2. Navigate to the project directory:
   ```sh
   cd school-backend
   ```
3. Create a virtual environment:
   ```sh
   python -m venv venv
   ```
4. Activate the virtual environment:
   - On Windows:
     ```sh
     venv\Scripts\activate
     ```
   - On macOS and Linux:
     ```sh
     source venv/bin/activate
     ```
5. Install the dependencies:
   ```sh
   pip install -r requirements.txt
   ```

### Running the application

1. Apply the migrations:
   ```sh
   python manage.py migrate
   ```
2. Run the development server:
   ```sh
   python manage.py runserver
   ```

The application will be available at `http://127.0.0.1:8000/`.
