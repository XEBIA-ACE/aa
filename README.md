# Authentication Service


aaa


## Repository

This project's repository can be found at:
`aa`

## Getting Started

1.  **Environment Variables:** Copy `.env.example` to `.env` and update the variables for your environment:
    ```bash
    cp .env.example .env
    ```
    Ensure you configure:
    * `PORT` (default: `3000`)
    * `MONGODB_URI` (if `use_mongoose` is `y`, default: `mongodb://localhost:27017/aa`)
    * `REDIS_URI` (if `use_redis` is `y`, default: `redis://localhost:6379`)
    * Add any other required secrets or configurations.

2.  **Install Dependencies:**
    ```bash
    npm install
    ```

3.  **Start the Service:**
    ```bash
    npm run dev
    ```
    The service should now be running on `http://localhost:3000`.

## API Documentation


The API documentation (Swagger UI/OpenAPI) is available at `http://localhost:3000/api-docs`.


## Health Check

-   `GET /api/health` returns `{ status: 'ok' }`

## Technologies Used

* **Node.js**: Version `20`
* **Express**: Version `^4.18.2`

* **MongoDB**: Connected via Mongoose


* **Redis**


* **Authentication**: JWT (JSON Web Tokens)


## Development Tools


* **Testing**: Jest


* **Linting**: ESLint


* **Formatting**: Prettier


* **Containerization**: Docker

* **Orchestration**: Docker Compose



## Contributing


Please see our [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute.


## Code of Conduct


Please adhere to a respectful and inclusive code of conduct.


## Security


Refer to [SECURITY.md](SECURITY.md) for information on reporting security vulnerabilities.


## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

## Author

**Xebia ACE** <ace@xebia.com>
